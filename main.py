#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (145 characters) to /output/entry.txt:
the "your session has expired, please log in again" notice,
rewritten to be as funny and as painful as possible.
"""

import os

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Your session has expired. The essay you finished at 3 a.m. "
    "has been returned to the void. Please log in again and write "
    "it worse the second time."
)


def main():
    assert len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} characters, over the {MAX_CHARS} limit"
    )
    assert "\n" not in LINE, "entry must be exactly one line"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back: the graded file must be exactly this one line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "written entry differs from the line"
    assert 1 <= len(written) <= MAX_CHARS
    print(LINE)


if __name__ == "__main__":
    main()
