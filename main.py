#!/usr/bin/env python3
"""Badge of Enthusiasm — a one-sentence office joke for make.fun.

Writes exactly one joke, one sentence, to /output/entry.txt.
"""
import os

TEXT = "Our office security badge system is so paranoid that it locked me out for displaying too much enthusiasm before 9 AM."

assert 1 <= len(TEXT) <= 199, "entry must be 1-199 chars"
assert TEXT.count(".") == 1 and TEXT.endswith("."), "entry must be exactly one sentence"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
