#!/usr/bin/env python3
"""Entry program: copies the shipped front-page image to the output.

The image (entry.png, 1024x1024) is drawn by gen_image.py at build
time; this program only copies it, byte for byte, on every run.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1048576
MAX_W = 1024
MAX_H = 1024


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(SRC)
    dims = png_size(SRC)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes (max {MAX_BYTES})")
    if dims is None:
        problems.append("entry.png is not a readable PNG")
    elif dims[0] > MAX_W or dims[1] > MAX_H:
        problems.append(f"entry.png is {dims[0]}x{dims[1]} (max {MAX_W}x{MAX_H})")
    for p in problems:
        print("gate would refuse:", p, file=sys.stderr)
    if not problems and dims is not None:
        print(f"entry.png copied: {size} bytes, {dims[0]}x{dims[1]} pixels")


if __name__ == "__main__":
    main()
