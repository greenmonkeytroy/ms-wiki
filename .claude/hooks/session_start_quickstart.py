#!/usr/bin/env python3
"""SessionStart hook: surface the ms-wiki quick start guide."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "session-quickstart.md")

with open(GUIDE, "r", encoding="utf-8") as fh:
    content = fh.read()

print(json.dumps({
    "systemMessage": content,
    "hookSpecificOutput": {
        "hookEventName": "SessionStart",
        "additionalContext": content,
    },
}))
