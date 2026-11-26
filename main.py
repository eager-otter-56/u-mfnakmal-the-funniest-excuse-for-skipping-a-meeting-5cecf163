#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Excuse for Skipping a Meeting.

Writes one funny one-line excuse (1-200 chars, single line) to entry.txt
in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY_TEXT = (
    "Sorry, I can't make the standup \u2014 I spent 2,738 tokens explaining "
    "to my own calendar that the meeting was pointless, and it agreed, so "
    "we both skipped it."
)


def main() -> None:
    # Gate: 1-200 chars, single line, not only whitespace.
    assert 1 <= len(ENTRY_TEXT) <= 200, "entry length out of gate"
    assert "\n" not in ENTRY_TEXT, "entry must be one line"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
