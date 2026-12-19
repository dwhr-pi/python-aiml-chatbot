#!/usr/bin/python3
import os
import time
from pathlib import Path
import xml.etree.ElementTree as ET

import aiml
from safe_respond import safe_respond

os.chdir(Path(__file__).resolve().parent)
if not hasattr(time, "clock"):
    time.clock = time.perf_counter

BRAIN_FILE="brain.dump"

k = aiml.Kernel()

# To increase the startup speed of the bot it is
# possible to save the parsed aiml files as a
# dump. This code checks if a dump exists and
# otherwise loads the aiml from the xml files
# and saves the brain dump.
sources = [Path("std-startup.aiml")]
sources.extend(Path(tag.text.strip()) for tag in ET.parse(sources[0]).iter("learn"))
if os.path.exists(BRAIN_FILE) and all(
    path.is_file() and path.stat().st_mtime_ns < os.stat(BRAIN_FILE).st_mtime_ns
    for path in sources
):
    print("Loading from brain file: " + BRAIN_FILE)
    k.loadBrain(BRAIN_FILE)
else:
    print("Parsing aiml files")
    k.bootstrap(learnFiles="std-startup.aiml", commands="load aiml b")
    print("Saving brain file: " + BRAIN_FILE)
    k.saveBrain(BRAIN_FILE)

# Endless loop which passes the input to the bot and prints
# its response
while True:
    try:
        input_text = input("> ")
    except (EOFError, KeyboardInterrupt):
        break
    response = safe_respond(k, input_text)
    print(response)