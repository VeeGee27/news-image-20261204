#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the output directory.

The entry image is drawn ahead of time and stored in this repository as
entry.png. This program only copies it to $MAKEFUN_OUTPUT_DIR/entry.png.
It uses the standard library only, reads nothing but entry.png next to
this file, and writes the same bytes on every run.
"""

import os
import shutil


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
