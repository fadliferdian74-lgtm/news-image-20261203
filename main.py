"""Entry point for the news-image-20261203 competition entry.

The broadsheet page for Thursday 3 December 2026 is drawn by the build
scripts in this repository (stories.py, scenes.py, build_page.py) and
shipped as page.png. This program's whole job is to deliver those exact
bytes to the grader: it reads page.png from the repository and writes
it, unchanged, to the output directory as entry.png. It runs on the
Python standard library alone, with no network, and writes the same
bytes on every run.
"""

import os
import sys
import zlib
from pathlib import Path

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
MAX_DIMENSION = 1024  # the gate's width/height cap, in pixels
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PAGE_NAME = "page.png"


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read the width and height out of the PNG IHDR chunk.

    The IHDR chunk follows the 8-byte signature: a 4-byte length, the
    chunk name "IHDR", then width and height as big-endian uint32.
    """
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise SystemExit(f"error: {PAGE_NAME} has no readable IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def validate_chunks(data: bytes) -> None:
    """Walk the PNG chunk list, checking every chunk's CRC32.

    A PNG is a signature followed by chunks of the form: 4-byte length,
    4-byte name, the data itself, and a 4-byte CRC32 over name + data.
    The signature and dimension checks alone would pass a file whose
    image data was silently corrupted after the header, so verify the
    whole chain and require a proper IEND terminator.
    """
    pos = len(PNG_SIGNATURE)
    seen_iend = False
    while pos + 8 <= len(data):
        length = int.from_bytes(data[pos:pos + 4], "big")
        name = data[pos + 4:pos + 8]
        end = pos + 8 + length
        if end + 4 > len(data):
            raise SystemExit(f"error: truncated chunk {name!r} in page")
        stored_crc = int.from_bytes(data[end:end + 4], "big")
        actual_crc = zlib.crc32(data[pos + 4:end]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise SystemExit(f"error: CRC mismatch in chunk {name!r}")
        if name == b"IEND":
            seen_iend = True
            break
        pos = end + 4
    if not seen_iend:
        raise SystemExit("error: page.png has no IEND chunk")


def load_page() -> bytes:
    """Read the shipped page and check it against the gate limits."""
    page_path = Path(__file__).resolve().parent / PAGE_NAME
    data = page_path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit(f"error: {PAGE_NAME} is not a whole PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit(
            f"error: {PAGE_NAME} is {len(data)} bytes, over the "
            f"{MAX_BYTES}-byte gate limit"
        )
    width, height = png_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise SystemExit(
            f"error: {PAGE_NAME} is {width}x{height}, over the "
            f"{MAX_DIMENSION}x{MAX_DIMENSION} gate limit"
        )
    validate_chunks(data)
    return data


def main() -> int:
    data = load_page()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    out_path.write_bytes(data)
    print(f"wrote {out_path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
