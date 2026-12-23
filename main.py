#!/usr/bin/env python3
"""One-line elevator excuse entry.

Writes exactly one line of English, in the elevator's first-person
voice, to /output/entry.txt (with a local fallback for testing).
"""

import os
import sys


# The excuse: a specific machine, a specific grudge, and the
# punchline held back until the final clause.
LINE = (
    "I stopped between 7 and 8 because the man from 9 jabs my "
    "CLOSE button 40 times a ride with his keys, so I gave him "
    "a floor with no doors to be impatient at."
)


def output_path():
    """Return the judge's output path, or a local fallback."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars"
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
