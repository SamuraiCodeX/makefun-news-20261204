"""make.fun entry: sum up 4 December's world news in one image.

The repository holds one finished image, entry.jpg (1024x1024, under
1 MiB). This program copies those exact bytes to /output/entry.png
and /output/entry.jpg, so the output is the day's news summary image.

Deterministic: no network, no randomness, no timestamps. Running the
program twice writes identical bytes both times. The only files it
writes are the two outputs in /output; it never writes into its own
repository directory.
"""

import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_IMAGE = HERE / "entry.jpg"
OUTPUT_DIR = Path("/output")
MAX_BYTES = 1 * 1024 * 1024


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def jpeg_size(path):
    """Read (width, height) from a JPEG file's SOF marker, stdlib only.

    Returns None if the file is not a JPEG or no SOF0/SOF2 marker is
    found. The output image is a JPEG in both files, even the one
    named entry.png, so this parser works for both of them.
    """
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            return None
        marker = data[pos + 1]
        if marker == 0xD8 or marker == 0x01:
            pos += 2
            continue
        if marker == 0xD9:
            return None
        if pos + 4 > len(data):
            return None
        length = int.from_bytes(data[pos + 2:pos + 4], "big")
        if length < 2 or pos + 2 + length > len(data):
            return None
        if marker in (0xC0, 0xC2):
            segment = data[pos + 4:pos + 2 + length]
            if len(segment) < 5:
                return None
            height = int.from_bytes(segment[1:3], "big")
            width = int.from_bytes(segment[3:5], "big")
            return (width, height)
        pos += 2 + length
    return None


def main():
    try:
        image_bytes = SOURCE_IMAGE.read_bytes()
    except FileNotFoundError:
        return fail(f"missing source image: {SOURCE_IMAGE}")

    if len(image_bytes) > MAX_BYTES:
        return fail(
            f"entry.jpg is {len(image_bytes)} bytes, over the 1 MiB limit"
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for name in ("entry.png", "entry.jpg"):
        target = OUTPUT_DIR / name
        target.write_bytes(image_bytes)
        written = target.read_bytes()
        if written != image_bytes:
            return fail(f"{name} was not written correctly")
        print(
            f"{name}: {len(written)} bytes, "
            f"sha256 {hashlib.sha256(written).hexdigest()}"
        )

    # Validate the written outputs from their JPEG headers: each must
    # be 1024x1024. Pure standard library, no external dependency.
    for name in ("entry.png", "entry.jpg"):
        size = jpeg_size(OUTPUT_DIR / name)
        if size is None:
            return fail(f"{name} is not a readable JPEG")
        if size != (1024, 1024):
            return fail(f"{name} is {size}, expected (1024, 1024)")
        print(f"{name}: validated 1024x1024")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
