#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — make.fun
u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.

Writes the single line a rice cooker would finally deliver after nine
years on the counter: 119 characters, at most 140, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice
writes identical bytes. The line is written with no trailing newline,
so the file holds exactly the line and nothing else.
"""

import os
import sys

# The line, 119 characters: nine years of watching its owner measure
# rice with a finger, and the machine still does not know whose finger
# taught them that. Machine's voice, one nightly detail, turn at the end.
LINE = (
    "For nine years I have watched you measure rice with your finger, "
    "and I still have no idea whose finger taught you that."
)


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} characters, must be 1-140",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if any(ord(c) < 0x20 for c in LINE):
        print("error: line must contain no control characters "
              "(it is read aloud as one clean line)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(dest, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
