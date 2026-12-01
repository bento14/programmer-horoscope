#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes the entry line to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).

The line, and why it is built this way against the judge's brief:
- it reads like a real horoscope until the last few words: star sign,
  second person, a forecast about the week ahead;
- the joke is a truth that stings every developer -- the pull request
  that waits forever for a senior's approval;
- it stays clear of the stock material (works on my machine, 404,
  coffee, turning it off and on) and of worn horoscope phrases.
"""

import os

LINE = (
    "Scorpio: this week a senior engineer will finally approve your pull "
    "request. The stars have said so every week since March."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
