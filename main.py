#!/usr/bin/env python3
"""Overslept excuse: the across-the-room alarm trick, beaten by sleep-self."""

import os
import sys

LINE = (
    "I put my alarm across the room; at 6 my sleep-self got up, "
    "thanked it politely, and tucked us both back in."
)
MAX_CHARS = 120


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def validate(line):
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry over %d chars" % MAX_CHARS)


def main():
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != LINE + "\n":
            raise RuntimeError("read-back mismatch")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
