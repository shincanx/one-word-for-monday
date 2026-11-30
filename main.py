"""One Word for Monday entry.

Writes one replacement word for Monday to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network, no input files.
"""

import os

LINE = "Launchday"


def main() -> None:
    # Gate: /output/entry.txt must be 1-20 UTF-8 characters, one word.
    # Craft pick: "Launchday" reads as a name, is brisk not gloomy, and slots
    # into Monday's sentences — ranked top by TokenRouter over Kickoff/Firstlight.
    text = LINE.strip()
    assert 1 <= len(text) <= 20, f"entry is {len(text)} chars, gate is 1-20"
    assert " " not in text, "entry must be a single word"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
