#!/usr/bin/env python3
"""news-image-20261205 entry: copy the built image to /output/entry.png.

The image (entry.png, beside this file) sums up the world news of Saturday
5 December 2026 in one square picture. The program only copies it; it runs
with no network and writes the same bytes on every run.
Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_PX = 1024

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")


def gate_refusals(path):
    """Mirror the kit's picture gate: PNG, <=1 MiB, <=1024x1024 px."""
    refusals = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        refusals.append(f"entry.png is {size} bytes, over the 1 MiB limit")
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        refusals.append("entry.png is not a PNG")
        return refusals
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_PX or height > MAX_PX:
        refusals.append(f"entry.png is {width}x{height}, over the 1024x1024 limit")
    return refusals


refusals = gate_refusals(SRC)
if refusals:
    for r in refusals:
        print("REFUSAL:", r, file=sys.stderr)
    sys.exit(1)

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
print(f"copied entry.png ({os.path.getsize(DST)} bytes) to {DST}", file=sys.stderr)
