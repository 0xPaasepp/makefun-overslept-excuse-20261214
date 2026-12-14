#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — make.fun entry.

Writes one oversleeping excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, for local runs).
The gate accepts UTF-8 text of 1 to 120 characters, not only whitespace.

The line twists the oldest alarm trick there is — putting it across the
room so you have to get up — by letting the half-asleep self win anyway:
it gets up, thanks the alarm, and tucks both selves back in. The excuse
is clear in one reading, the image is specific, and the punch lands on
the last four words.
"""

import os
import sys

LINE = (
    "I put my alarm across the room; at 6 my sleep-self got up, "
    "thanked it politely, and tucked us both back in."
)

MAX_CHARS = 120


def output_path():
    """Return where the entry text belongs for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def validate(line):
    """Check the line against the gate before anything is written."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d cap" % (len(line), MAX_CHARS)
        )


def main():
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back does not match the entry line")

    print(LINE)
    print("wrote %s (%d characters, cap %d)" % (path, len(LINE), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
