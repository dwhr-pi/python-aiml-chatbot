"""Robuste Eingabeschicht für python-aiml/Alice.

Verwendung im Eingabe-Loop:
    from safe_respond import safe_respond
    response = safe_respond(k, input_text)
    print(response)
"""

import re


def _math_question(text):
    match = re.fullmatch(
        r"(?:(was ist|wie viel ist|wieviel ist|what is)\s+)?"
        r"(10|[0-9])\s*(plus|minus|mal|geteilt durch|times|divided by|[+*/×÷-])\s*(10|[0-9])\s*[?]?",
        text, re.I,
    )
    if not match:
        return text
    prefix, left, op, right = match.groups()
    op = op.lower()
    english = (prefix or "").lower() == "what is" or op in ("times", "divided by")
    symbols = {"+": "plus", "-": "minus", "*": "times" if english else "mal",
               "/": "divided by" if english else "geteilt durch"}
    op = op.replace("×", "*").replace("÷", "/")
    question = "WHAT IS" if english else "WAS IST"
    return f"{question} {left} {symbols.get(op, op)} {right}"


def safe_respond(kernel, input_text, session_id=None):
    """Return a user-facing response instead of aborting on blank/bad input."""
    if input_text is None:
        return "Bitte gib eine Frage ein."
    try:
        text = str(input_text).strip()
    except Exception:
        return "Die Eingabe konnte nicht gelesen werden. Bitte versuche es erneut."
    if not text:
        return "Bitte gib eine Frage ein."
    try:
        text = _math_question(text)
        answer = kernel.respond(text) if session_id is None else kernel.respond(text, session_id)
        return answer.strip() if answer and answer.strip() else "Dazu habe ich noch keine passende Antwort. Bitte formuliere die Frage anders."
    except Exception:
        # A failed template can leave python-aiml's input stack dirty.
        if hasattr(kernel, "_deleteSession"):
            kernel._deleteSession(session_id if session_id is not None else kernel._globalSessionID)
        return "Die Frage konnte nicht verarbeitet werden. Bitte versuche es erneut."
