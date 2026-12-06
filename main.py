#!/usr/bin/env python3
"""Render the 6 December 2026 front page.

This entry is a static image: the artwork lives in ``entry.png`` and this
script only copies it into the grader's output directory, verifying that
the file is a real PNG of the expected size first.

Pure standard library only (``os`` / ``shutil`` / ``sys`` / ``pathlib``).
No network access, no third-party dependencies, no side effects beyond
writing the single output file.
"""

import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # the entry must stay under 1 MiB


def _png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from a PNG IHDR chunk (bytes 16..24)."""
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / OUTPUT_NAME

    data = source.read_bytes()
    if data[:8] != PNG_MAGIC:
        print("error: entry.png is not a PNG file", file=sys.stderr)
        return 1
    if len(data) < 33 or data[12:16] != b"IHDR":
        print("error: entry.png has no valid IHDR chunk", file=sys.stderr)
        return 1

    width, height = _png_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(
            f"error: entry.png is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}",
            file=sys.stderr,
        )
        return 1
    if len(data) > MAX_BYTES:
        print(
            f"error: entry.png is {len(data)} bytes, over the "
            f"{MAX_BYTES} byte limit",
            file=sys.stderr,
        )
        return 1

    shutil.copyfile(source, destination)

    # Verify the copy landed byte-identical before reporting success.
    if destination.read_bytes() != data:
        print("error: output differs from entry.png", file=sys.stderr)
        return 1

    print(f"wrote {destination} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
