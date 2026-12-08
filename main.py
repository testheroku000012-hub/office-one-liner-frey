#!/usr/bin/env python3
"""Office One-Liner entry for The Office One-Liner Open.

Writes exactly one short joke about office life to /output/entry.txt.
Standard library only, fully deterministic: the same bytes every run.
"""

import os
import sys

JOKE = (
    "The office plant has outlasted three managers, two reorgs, "
    "and one round of layoffs \u2014 at this point HR should be "
    "taking notes from it, not watering it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = JOKE
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space.
    if not text.strip() or not 1 <= len(text) <= 280:
        print("entry fails the 1-280 character gate", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
