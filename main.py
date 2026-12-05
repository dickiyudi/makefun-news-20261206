"""News image entrypoint: copy the bundled front page to the output dir.

Pure standard library only. No rendering happens here: entry.png is a
pre-rendered 1024x1024 newspaper front page bundled in this repo. The
entrypoint verifies the PNG signature and its 1024x1024 IHDR dimensions,
then copies it byte-for-byte to MAKEFUN_OUTPUT_DIR.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def check_png(data):
    """Return (ok, reason). Verifies magic bytes and IHDR dimensions."""
    if len(data) < 33:
        return False, "file too small to be a PNG"
    if data[:8] != PNG_MAGIC:
        return False, "bad PNG signature"
    if data[12:16] != b"IHDR":
        return False, "first chunk is not IHDR"
    width, height = struct.unpack(">II", data[16:24])
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        return False, "expected 1024x1024, got %dx%d" % (width, height)
    return True, ""


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"

    if not src.is_file():
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1

    data = src.read_bytes()
    if len(data) == 0:
        print("entry.png is empty", file=sys.stderr)
        return 1
    ok, reason = check_png(data)
    if not ok:
        print("entry.png failed verification: %s" % reason, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    dest_dir = Path(out_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(src, dest)

    copied = dest.read_bytes()
    if copied != data:
        print("copied file does not match entry.png", file=sys.stderr)
        return 1

    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (dest, len(data), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
