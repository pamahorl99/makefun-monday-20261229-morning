#!/usr/bin/env python3
"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Writes one funny Monday-morning excuse line (<=160 chars)
to /output/entry.txt, per the make.fun kit gate.

The joke: the dream commute felt so real that waking up
tired from it is, emotionally, a full shift worked.
"""
import os
from pathlib import Path

MAX_CHARS = 160

LINE = (
    "Sorry I'm late — my alarm rang at 6:30, I dreamed I'd already "
    "commuted in and impressed you, then woke up exhausted from a "
    "shift I never worked."
)


def validate(line: str) -> str:
    """Return the stripped line, asserting the kit's one-line rules."""
    line = line.strip()
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
