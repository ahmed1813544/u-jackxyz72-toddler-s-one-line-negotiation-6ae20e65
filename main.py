#!/usr/bin/env python3
"""Toddler's One-Line Negotiation.

Writes one funny line a toddler says while negotiating with a parent
over bedtime, vegetables, or one more story, to /output/entry.txt.
"""

import os

LINE = "I will eat the broccoli if you eat the bedtime first."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate: 1-120 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
