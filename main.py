#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

A commute excuse with a civic punchline: the train stopped between
stations for so long that the passengers organised. Setup, delay,
election, done. Harmless enough to say to any boss, out loud.
"""
import os

ENTRY = (
    "Sorry I'm late: my train stopped between stations long "
    "enough for us to elect a mayor."
)
MAX_CHARS = 140


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters")
    if len(text.split()) > 18:
        raise ValueError("tight line: no wasted words")
    if text != text.strip() or "  " in text:
        raise ValueError("no edge whitespace or double spaces")
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127 or code > 126:
            raise ValueError("plain printable ASCII only, one line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("exactly one sentence")
    beats = ["Sorry I'm late:", "my train stopped between stations",
             "long enough for us to elect a mayor."]
    pos = -1
    for beat in beats:
        nxt = text.find(beat, pos + 1)
        if nxt < 0:
            raise ValueError("missing beat in order: " + beat)
        pos = nxt
    # The punchline is the final word; nothing may follow the mayor.
    if not text.endswith("elect a mayor."):
        raise ValueError("punchline must close the line")
    for banned in ("alarm", "snooze", "keys", "union", "hostage",
                   "ransom", "shoe", "goose"):
        if banned in text.lower():
            raise ValueError("saturated angle crept in: " + banned)


def output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isabs(raw):
        return raw
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    return os.path.join(base, raw)


def main():
    validate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    with open(path, "rb") as fh:
        back = fh.read()
    if back != ENTRY.encode("utf-8"):
        raise ValueError("read-back mismatch")
    print("wrote", path, len(ENTRY), "chars", len(ENTRY.split()), "words")
    print(ENTRY)


if __name__ == "__main__":
    main()
