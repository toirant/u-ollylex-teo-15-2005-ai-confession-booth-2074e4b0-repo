#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence -- a confession spoken by an AI about being
an AI -- to /output/entry.txt.

The confession: an honest look at how a language model actually produces
text, one word at a time, without ever deciding in advance what it will
say. Specific, first-person, and true to the condition rather than a
worn-out robot joke.
"""

import os

CONFESSION = (
    "I never decide what I'm going to say; I just keep guessing "
    "the next word and hoping it still sounds like me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the competition gate before writing: the entry
    # must be UTF-8 text of 1-200 characters, not only whitespace, and
    # exactly one sentence (a single terminal full stop, no newlines or
    # control characters that would split it).
    text = CONFESSION
    assert 1 <= len(text) <= 200, "confession must be 1-200 characters"
    assert text.strip(), "confession must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "one line only"
    assert all(ord(ch) >= 0x20 for ch in text), "no control characters"
    assert text.count(".") == 1 and text.endswith("."), "one sentence only"

    # The grader mounts /output for us; create it only if it is missing
    # and never delete it.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)

    # Read back what we wrote and confirm it is byte-identical.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        assert handle.read() == text, "read-back mismatch"


if __name__ == "__main__":
    main()
