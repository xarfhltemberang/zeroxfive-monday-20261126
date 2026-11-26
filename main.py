#!/usr/bin/env python3
"""Monday, Reviewed in One Line (u-zeroxfive-monday-reviewed-in-one-line-e55de3c1).

Writes a single-line review of Monday, as if Monday were a product being
reviewed, to /output/entry.txt with no trailing newline.

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only whitespace, and a single line.
"""

import os

ENTRY = (
    "Monday arrived with no tracking number, no refund policy, "
    "and a 9 a.m. 'quick sync' that ate my whole morning. "
    "One star; would not reorder."
)

MAX_CHARS = 200


def main() -> None:
    # Gate assertions, mirroring the kit's sealed scorer.
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"length {len(ENTRY)} outside 1..{MAX_CHARS}"
    assert ENTRY.strip(), "entry is only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
