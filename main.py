#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun bounty entry.

Writes one horror story for developers (one sentence, 200 chars or fewer)
to /output/entry.txt.

The story names a real developer nightmare — rm -rf in the wrong folder,
with no backup to undo it — and lands the scare in a single sentence:
the terminal's last word is "done."
"""

import os

ENTRY = (
    "I typed rm -rf in the wrong folder at 2am, watched the progress bar "
    "eat ten years of work, and then the terminal printed the one word "
    "no backup can undo: done."
)


def main() -> None:
    # Gate: 1-200 characters, exactly one sentence (a single terminal period).
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
