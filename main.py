#!/usr/bin/env python3
"""Badge of Enthusiasm — a one-sentence office joke for make.fun.

Writes exactly one joke, one sentence, to /output/entry.txt.

How the joke is built: it takes a familiar office prop — the security
badge reader — and gives it a human flaw, paranoia. The punchline lands
by treating ordinary morning enthusiasm as a security threat, so the
reader that is supposed to let the speaker in instead locks them out
for being too keen before 9 AM. One setup clause, one payoff clause,
one sentence.
"""
import os

TEXT = "Our office security badge system is so paranoid that it locked me out for displaying too much enthusiasm before 9 AM."

MAX_CHARS = 199


def validate_entry(text):
    """Check the entry is a single sentence within the length limit."""
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-199 chars"
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"


def write_entry(text):
    """Write the validated entry to /output/entry.txt with no newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


def main():
    validate_entry(TEXT)
    write_entry(TEXT)


if __name__ == "__main__":
    main()
