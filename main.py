#!/usr/bin/env python3
"""One-line complaint text from a houseplant forgotten for a week.

Writes only to $MAKEFUN_OUTPUT_DIR (default /output).
"""
import os

LINE = (
    "Day 7: you charged your phone to 100% six times; "
    "I'm at 2%, and photosynthesis isn't a charger."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
