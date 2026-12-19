"""Local web interface for the AIML chatbot."""
import json
import os
import re
import threading
import time
import xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import aiml

from safe_respond import safe_respond

ROOT = Path(__file__).resolve().parent
ADDRESS = ("127.0.0.1", 8765)
HOST = "%s:%d" % ADDRESS
lock = threading.Lock()
sessions = {}


class WebKernel(aiml.Kernel):
    # Only load files from the startup manifest. Never run shell commands.
    def _processLearn(self, elem, sessionID):
        return ""

    def _processSystem(self, elem, sessionID):
        return ""


def load_bot():
    # python-aiml 0.9.2 still uses the timer removed in Python 3.8.
    if not hasattr(time, "clock"):
        time.clock = time.perf_counter
    bot = WebKernel()
    bot.verbose(False)
    paths = dict.fromkeys(node.text.strip() for node in ET.parse("std-startup.aiml").iter("learn"))
    for path in paths:
        if Path(path).is_file():
            bot.learn(path)
        else:
            print("Datei fehlt:", path)
    print(bot.numCategories(), "Regeln geladen", flush=True)
    return bot


class ChatHandler(BaseHTTPRequestHandler):
    def reply(self, body, mime="application/json"):
        if isinstance(body, dict):
            body = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path != "/" or self.headers.get("Host") != HOST:
            return self.send_error(404)
        self.reply((ROOT / "chat.html").read_bytes(), "text/html")

    def do_POST(self):
        if (self.path != "/chat" or self.headers.get("Host") != HOST
                or self.headers.get("Origin") != "http://" + HOST
                or self.headers.get_content_type() != "application/json"):
            return self.send_error(403)
        try:
            size = int(self.headers["Content-Length"])
            if not 0 < size <= 16384:
                raise ValueError
            data = json.loads(self.rfile.read(size))
            sid = data["session"]
            message = data["message"].strip()
            if not re.fullmatch("[a-f0-9-]{36}", sid) or not 1 <= len(message) <= 1000:
                raise ValueError
        except (ValueError, KeyError, TypeError, AttributeError):
            return self.send_error(400)
        with lock:
            now = time.monotonic()
            for old in list(sessions):
                if now - sessions[old] > 3600:
                    bot._deleteSession(old)
                    del sessions[old]
            sessions[sid] = now
            answer = safe_respond(bot, message, session_id=sid)
        self.reply({"answer": answer})


if __name__ == "__main__":
    os.chdir(ROOT)
    with ThreadingHTTPServer(ADDRESS, ChatHandler) as server:
        bot = load_bot()
        print("http://" + HOST, flush=True)
        server.serve_forever()
