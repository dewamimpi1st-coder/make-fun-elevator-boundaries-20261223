#!/usr/bin/env python3
"""Write the elevator's one-line excuse to entry.txt."""

import os
from pathlib import Path


def build_line():
    hiding_spot = "I am hiding between 3 and 4"
    grudge = "from the toddler who licks my alarm button and calls it ice cream"
    punchline = "a machine has boundaries."
    return f"{hiding_spot} {grudge}; {punchline}"


def check_line(line):
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if not line.startswith("I "):
        raise ValueError("line must be in the elevator's first-person voice")
    if line[0] in "\"'" or line[-1] in "\"'":
        raise ValueError("line must not be wrapped in quotation marks")
    if line != line.strip():
        raise ValueError("line must not carry surrounding whitespace")
    return line


def main():
    line = check_line(build_line())
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Exactly the one line: no title, no quotes, no trailing newline.
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
