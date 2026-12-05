#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty entry.

Writes the one-line entry to /output/entry.txt, exactly as given,
with no trailing newline. Python 3, stdlib only.
"""

import os

ENTRY = (
    "Surf Bali at sunrise, hike a live volcano by noon, and feast on "
    "rendang under the stars \u2014 Indonesia packs a lifetime of wonder "
    "into a single trip, and you'll leave already planning your return."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, line=ENTRY):
    """Write the entry line to path, creating parent dirs as needed."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(line)}")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main():
    write_entry()


if __name__ == "__main__":
    main()
