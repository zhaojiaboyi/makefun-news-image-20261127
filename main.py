#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261127 bounty (Python 3, stdlib only).

The entry is the picture: entry.png sits beside this file in the repository,
drawn by gen_image.py from the day's reporting. All this program does is copy
that file to the output directory, where the gate and the judge read it.
The same bytes come out on every run because the input never changes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
DEST = os.path.join(OUT_DIR, "entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_EDGE = 1024


def check_png(path):
    """Refuse to hand in a file the gate would reject: wrong magic, over
    1 MiB, or wider/taller than 1024 px (read from the IHDR chunk)."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        return f"entry.png is {size} bytes, over the 1 MiB cap"
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != PNG_MAGIC or head[12:16] != b"IHDR":
        return "entry.png does not start with a PNG signature and IHDR chunk"
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_EDGE or height > MAX_EDGE:
        return f"entry.png is {width}x{height}, over the 1024x1024 cap"
    return None


def main():
    if not os.path.isfile(SOURCE):
        print(f"entry.png not found beside main.py (looked in {HERE})", file=sys.stderr)
        return 1
    problem = check_png(SOURCE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
