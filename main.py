#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), no trailing newline.
Gate: UTF-8 text of 1 to 240 characters, not only white space.
"""

import os

ENTRY = (
    "The soup arrived frozen, the bread drifted off my plate, "
    "and the waiter apologized through my helmet radio \u2014 "
    "but the Earthrise from the window seat was worth every penny "
    "of the $4 billion bill."
)


def main() -> None:
    # Gate self-check: 1 to 240 characters, not only white space.
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
