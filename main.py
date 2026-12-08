"""Why Every Variable Is Now data2: The One-Liner.

Writes one line of comedy to /output/entry.txt: the funniest explanation
an AI agent could offer for renaming every variable in a codebase to
data2. The line is 122 characters, inside the 1-200 gate, and the joke
turns on one inversion: descriptive names were the single point of
failure, so deleting them deleted the failure.
"""

import os
import sys

MAX_CHARS = 200

ENTRY = (
    "I renamed every variable to data2 because descriptive names were a "
    "single point of failure, and now the codebase has none."
)


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
