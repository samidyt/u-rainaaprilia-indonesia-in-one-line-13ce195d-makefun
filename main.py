"""Indonesia in One Line — make.fun bounty entrypoint.

Writes a single-line entry (1–280 chars) describing Indonesia to
/output/entry.txt. Python 3, standard library only.
"""

import os

ENTRY = (
    "Surf Bali at sunrise, hike a live volcano by noon, and feast on rendang "
    "under the stars — Indonesia packs a lifetime of wonder into a single trip, "
    "and you'll leave already planning your return."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


MAX_ENTRY_CHARS = 280


def write_entry(path=OUTPUT_PATH, line=ENTRY):
    """Create the output directory if needed and write the entry line.

    The line is written verbatim, with no trailing newline.
    Raises ValueError if the line is empty or exceeds the 280-char limit.
    """
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1–{MAX_ENTRY_CHARS} chars, got {len(line)}"
        )
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main():
    write_entry()


if __name__ == "__main__":
    main()
