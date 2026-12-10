#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt.
"""

import os

JOKE = (
    "Our smart doorbell now interviews visitors before it rings "
    "\u2014 it has rejected my mother-in-law twice, once for "
    "\u201clow energy\u201d and once for \u201cvibes\u201d."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Keep the entry exactly one line: no trailing newline, no line breaks.
    assert "\n" not in JOKE
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
