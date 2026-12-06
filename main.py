#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Sum up 5 December's world news
in one image" (news-image-20261205), v3.

The front page is drawn by gen_image.py at build time and committed as
entry.png. This program copies that image into the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output), so every run produces
byte-identical output. Standard library only, no network.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
