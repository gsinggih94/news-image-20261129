#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261129 (Python 3.13, stdlib only).

Writes the finished image to /output/entry.png: the entry.png beside this
file, a one-page newspaper front page summing up Sunday 29 November 2026
(Spain snap election, Taiwan local elections and nuclear referendum, the
Kunar school blast, tankers mined in the Strait of Hormuz, Trump urging
Putin to halt action in Europe, SpaceX Starmind approval, plus the Macy's
100th Thanksgiving Parade and the Davis Cup final).

The image is drawn at build time by tools/render_image.py (Pillow + DejaVu,
run on the author's machine); this program only copies it, so it needs no
network, no third-party packages, and no randomness: two runs write the
same bytes. Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in
for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def picture_size(path):
    """(width, height) of a PNG from its IHDR chunk, else None."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 29 or not head.startswith(PNG_MAGIC):
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def refusals(path):
    """Each gate limit the picture at `path` is past, one line each."""
    found = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        found.append(
            f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})"
        )
    dims = picture_size(path)
    if dims is None:
        found.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        found.append(
            f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    return found


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    problems = refusals(src)
    if problems:
        for line in problems:
            print(f"main.py: {line}", file=sys.stderr)
        sys.exit(1)

    shutil.copyfile(src, dst)
    dims = picture_size(dst)
    # The copy must be byte-identical to the shipped image: verify it.
    with open(src, "rb") as fh:
        src_bytes = fh.read()
    with open(dst, "rb") as fh:
        dst_bytes = fh.read()
    if src_bytes != dst_bytes:
        print("main.py: copied file differs from entry.png", file=sys.stderr)
        sys.exit(1)
    print(
        f"main.py: wrote {dst} "
        f"({os.path.getsize(dst):,} bytes, {dims[0]}x{dims[1]} pixels)"
    )


if __name__ == "__main__":
    main()
