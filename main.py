#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt. Pure standard library only.
"""

import os

# Revised v2: dropped the "Review:" label and the "not thriving" repeat so
# the punchline lands cleanly; "waters me like a rumor" now opens the line.
LINE = (
    "Waters me like a rumor: rarely, briefly, only once I've started dying "
    "dramatically. My light is a window I can see but never reach. "
    "Verdict: not thriving \u2014 surviving out of spite."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
