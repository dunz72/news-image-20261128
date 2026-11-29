#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the output directory.

The World in One Day -- Saturday 28 November 2026. The image was rendered
locally during the build (PIL). This program is stdlib-only: it copies
entry.png, which sits next to this file, to $MAKEFUN_OUTPUT_DIR/entry.png,
validates the PNG signature and the 1 MiB size cap, and verifies the copy
byte-for-byte with SHA-256.
"""

import hashlib
import os
import struct
import sys

SOURCE = "entry.png"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SOURCE)
    if not os.path.isfile(src):
        fail(f"{SOURCE} not found next to main.py")
    with open(src, "rb") as fh:
        data = fh.read()
    if data[:8] != PNG_SIGNATURE:
        fail("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    # Validate the IHDR chunk: 8-byte signature, 4-byte length, "IHDR",
    # then width and height as big-endian uint32. Both must fit 1024x1024.
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        fail(f"entry.png is {width}x{height}, over the 1024x1024 cap")
    expected = hashlib.sha256(data).hexdigest()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    with open(dest, "rb") as fh:
        actual = hashlib.sha256(fh.read()).hexdigest()
    if actual != expected:
        fail("SHA-256 mismatch after copy")
    print(f"wrote {dest} ({len(data)} bytes, sha256 {actual})")


if __name__ == "__main__":
    main()
