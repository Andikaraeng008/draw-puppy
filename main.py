#!/usr/bin/env python3
"""Draw the Cutest Puppy - entry program for Make.fun bounty
u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8

Writes ONE cute puppy image to /output/entry.png (or argv[1]).
The image is pre-rendered (entry.png, shipped in this repo next to
main.py); this program only copies it, using the Python standard
library only, so it runs in the grader's pinned Python image
(`python3 -P -s /bot/main.py`), where Pillow is NOT available.
Deterministic: byte-identical output on every run.
"""
import os
import shutil
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    try:
        os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
        shutil.copyfile(SRC, OUT)
    except OSError:
        fallback = os.path.join("output", "entry.png")
        os.makedirs("output", exist_ok=True)
        shutil.copyfile(SRC, fallback)
        print("wrote", fallback)
        return
    print("wrote", OUT)


if __name__ == "__main__":
    main()
