#!/usr/bin/env python3
"""One image: a cat working the night shift at a convenience store.

The artwork ships beside this file as cat.png. At grading time
the program copies that PNG, byte for byte, to entry.png inside
MAKEFUN_OUTPUT_DIR (default /output), which is the single image
the competition judges.

Keeping the image as a real file instead of an embedded blob
keeps this entrypoint short, readable, and easy to audit: the
only behaviour here is a checked copy with a clear error if the
artwork is missing or is not actually a PNG.
"""

import os
import shutil
import sys
from pathlib import Path

# Version tag for the entered artwork; bumped per version.
ARTWORK_VERSION = "v1 tuxedo manager banana scan"

# PNG files start with this fixed eight-byte signature.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# The artwork lives next to this script in the repository.
SOURCE = Path(__file__).resolve().parent / "cat.png"


def load_artwork() -> bytes:
    """Read cat.png and verify it really is a PNG image."""
    if not SOURCE.is_file():
        raise FileNotFoundError(f"artwork missing: {SOURCE}")
    data = SOURCE.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("cat.png does not start with a PNG signature")
    if len(data) < 1024:
        raise ValueError("cat.png is suspiciously small for an entry")
    return data


def destination() -> Path:
    """Return the entry.png path, creating its folder if needed."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.png"


def main() -> int:
    """Copy the verified artwork to entry.png and report it."""
    data = load_artwork()
    target = destination()
    target.write_bytes(data)
    # Keep a second copy path check so a silent short write shows.
    written = target.stat().st_size
    if written != len(data):
        raise IOError(f"short write: {written} of {len(data)} bytes")
    print(f"wrote entry.png ({ARTWORK_VERSION}, {written} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
