#!/usr/bin/env python3
"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Writes one funny Monday-morning excuse line (<=160 chars)
to /output/entry.txt, per the make.fun kit gate.

The joke: the dream commute felt so real that waking up
tired from it is, emotionally, a full shift worked.
"""
import os

LINE = (
    "Sorry I'm late — my alarm rang at 6:30, I dreamed I'd already "
    "commuted in and impressed you, then woke up exhausted from a "
    "shift I never worked."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
