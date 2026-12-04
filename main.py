#!/usr/bin/env python3
"""Entry for make.fun news-image-20261204 (Python 3.13, stdlib only).

Copies the committed entry.png (drawn by draw.py with Pillow at build
time) to /output/entry.png, then validates its own output by reading it
back: PNG signature, IHDR size 1024x1024, total size at most 1 MiB.
Deterministic: the same bytes on every run.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def validate(path: Path) -> tuple[int, int, int]:
    """Read back a PNG and return (width, height, size). Raises on failure."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over 1 MiB")
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png is not a PNG (bad signature)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, need 1024x1024")
    return width, height, len(data)


def main() -> int:
    if not SRC.is_file():
        print(f"missing {SRC}", file=sys.stderr)
        return 1
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.png"
    shutil.copyfile(SRC, dest)
    width, height, size = validate(dest)
    sha = hashlib.sha256(dest.read_bytes()).hexdigest()
    print(f"entry.png: {width}x{height} {size} bytes sha256={sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
