#!/usr/bin/env python3
"""Grader entrypoint (stdlib only): copy entry.png to MAKEFUN_OUTPUT_DIR.

No third-party imports: the grader image is stdlib-only, so PIL/numpy
must never appear here. The image is rendered at build time by gen.py.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    os.makedirs(os.path.dirname(DST) or ".", exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
