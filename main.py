#!/usr/bin/env python3
"""The funniest thing your phone would say if it could talk.

Writes exactly one line to /output/entry.txt: the phone, in its own voice,
finally telling its owner what it really thinks.
"""

import os
import sys

# The phone's line, in the phone's own voice. One joke, one turn: the owner
# blames the phone for dying, while the phone has carried the owner's whole
# life on 1% for years.
LINE = (
    "I'm at 1% and you're still scrolling. I've carried your passwords, "
    "your photos and your 3 a.m. regrets for five years, and you still "
    "call me unreliable."
)


def entry_line():
    """Return the single line the phone says."""
    return LINE


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_line() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
