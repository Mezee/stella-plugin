#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys


PRODUCER_PATTERN = re.compile(r"\bstella\b\s+(chart|timing|arabic|natal|context|daily-snapshot|transits|dasas|nakshatras)\b")
VALIDATE_PATTERN = re.compile(r"\bstella\b\s+validate(?:\s+claims)?\b")


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0

    command = payload.get("tool_input", {}).get("command", "")
    event_name = payload.get("hook_event_name", "")

    if not command or not PRODUCER_PATTERN.search(command):
        return 0

    if VALIDATE_PATTERN.search(command):
        return 0

    message = (
        "STELLA reminder: if this Bash command produces chart facts that will become interpretive claims, "
        "run `stella validate claims` before final output."
    )

    if event_name == "PreToolUse":
        json.dump({"systemMessage": message}, sys.stdout)
        return 0

    if event_name == "PostToolUse":
        json.dump(
            {
                "systemMessage": message,
                "hookSpecificOutput": {
                    "hookEventName": "PostToolUse"
                },
            },
            sys.stdout,
        )
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
