#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one single-sentence excuse for arriving late to /output/entry.txt.
Python 3, standard library only. No network access, no files outside the
repository are read. Output is deterministic: every run writes identical bytes.
"""

import os

ENTRY = (
    "Sorry, my alarm went off, I turned it off, and then my bed made "
    "me a counter-offer I couldn't refuse."
)


def validate_entry(text: str) -> None:
    """One sentence, one line, 1-140 characters."""
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
