#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — variant A.

Concept: the calendar invite / meeting behaved like a living thing and
moved itself. No traffic, no alarm clock, no cat.
"""

import os

LINE = "My meeting rescheduled itself to 10 and sent me the invite at 9:59."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        with open(os.path.join(os.path.dirname(__file__), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
