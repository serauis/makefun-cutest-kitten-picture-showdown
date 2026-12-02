#!/usr/bin/env python3
"""Entry for the Cutest Kitten Picture Showdown: "A Daisy For You".

The picture shows a cream kitten in a woven basket holding a single
daisy between both front paws, offering it to the viewer.
Copies the bundled AI-generated kitten picture to /output/entry.png
after validating that it is a PNG within the contest caps
(at most 1024x1024 pixels and at most 1 MiB). Standard library
only, no network, no randomness, no clock: the output bytes are
identical on every run.
"""

import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def validate_png(data: bytes) -> tuple[int, int]:
    """Return (width, height) if data is a PNG within the caps."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB cap")
    if len(data) < 33 or not data.startswith(PNG_MAGIC):
        raise ValueError("image does not start with the PNG magic bytes")
    if data[12:16] != b"IHDR":
        raise ValueError("first PNG chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0:
        raise ValueError("image has a zero dimension")
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            f"image is {width}x{height}, over the 1024x1024 cap"
        )
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "assets" / "kitten.png"
    data = source.read_bytes()
    width, height = validate_png(data)
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)
    print(f"wrote {output} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
