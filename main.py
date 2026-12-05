#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the output directory.

The entry image is drawn ahead of time and stored in this repository as
entry.png (v3: 37 sourced stories for Friday 4 December 2026 — 13 fully
illustrated cards plus 24 briefs). This program only copies it to
$MAKEFUN_OUTPUT_DIR/entry.png.
It uses the standard library only, reads nothing but entry.png next to
this file, and writes the same bytes on every run.
"""

import hashlib
import os
import shutil
import sys


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    # Verify the copy byte-for-byte so a truncated or corrupted write
    # is caught here instead of silently reaching the grader.
    if _sha256(src) != _sha256(dst):
        print(
            "error: copied entry.png does not match the source "
            "(sha256 mismatch)",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
