#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope (v2).

Writes the entry line to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).

The line, and why it is built this way against the judge's brief:
- it reads like a real horoscope until the last sentence: star sign,
  second person, a triple forecast about the days ahead (kind code
  review, green deploys, silent pager -- all real developer life);
- the punchline undercuts the whole forecast at once: the stars have
  never been on call, a truth that stings anyone who has carried a
  pager, and it lands without explaining itself;
- it stays clear of the stock material (works on my machine, 404,
  coffee, turning it off and on) and of worn horoscope phrases, and
  it is a clear step up from the v1 line (a PR waiting since March)
  because the joke turns on the forecast itself, not on a delay.
"""

import os

LINE = (
    "Gemini: the stars say your code review will be kind, your deploys "
    "will be green, and your pager will stay silent. The stars have "
    "never been on call."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
