#!/usr/bin/env python3
"""Write one excuse for skipping a meeting.

The program holds a single fixed sentence, checks it against the
published 1-140 character gate, writes it to /output/entry.txt and
reads the file back to confirm the bytes match. Two runs produce the
same file, so the grading sandbox sees the same entry twice.

The excuse is a true story in miniature: a laptop that spent 47
minutes updating, then asked for a restart so it could finish
updating the update, and a human who stayed behind to supervise it.
The meeting never stood a chance against an update with a sequel.
"""

import os

# One excuse, first person, deadpan: the update that needed a sequel.
EXCUSE_LINE = (
    "My laptop spent 47 minutes updating, then asked me to restart "
    "so it could finish updating the update. I stayed to supervise it."
)

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 140


def main() -> None:
    size = len(EXCUSE_LINE)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-140")
    # 127 characters: most of the 140 budget, none wasted on decoration.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE_LINE)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != EXCUSE_LINE:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
