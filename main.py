#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes a single complaint, spoken by the tree itself, to
/output/entry.txt for the make.fun gate (UTF-8, 1-200 characters).
Standard library only.
"""

import os
import sys

LINE = (
    "Nobody refilled my water, straightened my crooked star, or "
    "evicted the cat from my branches since Dec 1, but sure, at "
    "6 a.m. I'm the one dropping needles on your presents."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies the gate and house rules."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line without tabs")
    if any(not 32 <= ord(ch) <= 126 for ch in line):
        raise ValueError("line must be printable ASCII only")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if line[0] in "\"'" or line[-1] in "\"'":
        raise ValueError("line must not be wrapped in quotes")
    if line[-1] not in ".!?":
        raise ValueError("line must end with . ! or ?")
    line.encode("ascii")  # plain ASCII only; raises UnicodeEncodeError


def main() -> int:
    validate(LINE)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    print(LINE)
    print(f"{len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
