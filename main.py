#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single line (<= 160 characters) to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

# v2 (revised): same 3 a.m. wake-up, tighter twist — tomorrow's worries
# preloaded, and the punch ("no snooze button") lands last.
ENTRY = (
    "v1.7.4: Fixed the 3 a.m. wake-up. "
    "It now arrives at 3:04, refreshed, with tomorrow's worries preloaded and no snooze button."
)

MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts the file's characters.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
