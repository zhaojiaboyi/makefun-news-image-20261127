#!/usr/bin/env python3
"""Entrypoint for the make.fun news-image-20261127 entry.

The artwork (entry.png) is committed beside this file; it was drawn offline
by gen_image.py from 27 November 2026 reporting. This program's only job is
to deliver those exact bytes to the grader's output directory, so every run
produces a byte-identical result. Python 3 standard library only.

Output directory: $MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import hashlib
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
BYTE_CAP = 1 << 20          # 1 MiB
EDGE_CAP = 1024             # max width/height in px


def inspect_png(data: bytes) -> str | None:
    """Return a problem string, or None if the bytes are a legal entry image."""
    if len(data) > BYTE_CAP:
        return f"image is {len(data)} bytes; the cap is {BYTE_CAP}"
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        return "image does not start with the PNG signature"
    if data[12:16] != b"IHDR":
        return "first chunk is not IHDR"
    width, height = struct.unpack(">II", data[16:24])
    if width > EDGE_CAP or height > EDGE_CAP:
        return f"image is {width}x{height}; the cap is {EDGE_CAP}x{EDGE_CAP}"
    return None


def main() -> int:
    if not ARTWORK.is_file():
        print(f"missing artwork: {ARTWORK}", file=sys.stderr)
        return 1
    data = ARTWORK.read_bytes()
    problem = inspect_png(data)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    dest.write_bytes(data)
    # Integrity check: what landed on disk must be exactly what we validated.
    written = dest.read_bytes()
    if hashlib.sha256(written).digest() != hashlib.sha256(data).digest():
        print("output bytes differ from validated artwork", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    print(f"entry.png: {width}x{height}, {len(data)} bytes -> {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
