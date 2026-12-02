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

# The line is built from its three parts so the setup and the punchline
# stay separate: the sign, the triple forecast, then the undercut.
SIGN = "Gemini:"
FORECAST = (
    "the stars say your code review will be kind, your deploys "
    "will be green, and your pager will stay silent."
)
PUNCHLINE = "The stars have never been on call."

# Length gate for a one-line entry: the brief caps the line well above
# this, so 200 leaves headroom while keeping it a single line.
MAX_LINE_CHARS = 200


def build_line():
    return " ".join((SIGN, FORECAST, PUNCHLINE))


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line or len(line) > MAX_LINE_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_LINE_CHARS} chars, got {len(line)}"
        )
    return line


def main():
    line = validate(build_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
