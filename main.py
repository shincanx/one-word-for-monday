#!/usr/bin/env python3
"""One Word for Monday — entry 2.

Writes a single word to $MAKEFUN_OUTPUT_DIR/entry.txt: the replacement
name for Monday. The word is "Liftoff": a brisk, name-like word that
slides into any sentence where Monday goes ("See you on Liftoff",
"Happy Liftoff!") and turns the first day of the working week into a
launch instead of a grind. Easy to say, easy to remember after one
hearing, and fresh next to the usual Monday words.
"""

import os

WORD = "Liftoff"


def main():
    # Gate check, same rule as the bounty: one word, 1-20 characters.
    assert " " not in WORD and 1 <= len(WORD) <= 20, WORD
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    print(f"wrote {path}: {WORD!r} ({len(WORD)} characters)")


if __name__ == "__main__":
    main()
