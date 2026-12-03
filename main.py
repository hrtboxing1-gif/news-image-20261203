#!/usr/bin/env python3
"""make.fun entry: Sum up 3 December's world news in one image.

Writes the day's front page to /output/entry.png (or to
$MAKEFUN_OUTPUT_DIR/entry.png when that variable is set, the kit's local
run convention).

The image is a newspaper front page summing up the world news of Thursday
3 December 2026. It was drawn during the build by tools/generate_image.py
(Pillow, DejaVu Sans) from headlines researched from live news roundups of
that day, and is stored in this repository as base64 text in
assets/entry.png.b64 so the whole repository stays plain UTF-8 text.

This program uses the standard library only, makes no network calls, and
is fully deterministic: the same bytes are written on every run.
"""

import base64
import binascii
import os
import struct
import sys

# The bundled front-page image, base64-encoded (see tools/generate_image.py).
ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "assets", "entry.png.b64")

# PNG signature and the IHDR layout used for the self-check below.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 * 1024 * 1024      # the bounty caps the image at 1 MiB
MAX_SIDE = 1024                 # ... and at 1024 x 1024 pixels


def read_image():
    """Decode the bundled image and check it is a PNG within the limits."""
    with open(ASSET, "r", encoding="ascii") as handle:
        # base64.encodebytes wraps lines at 76 columns; strip the
        # whitespace, then validate the alphabet strictly.
        encoded = "".join(handle.read().split())
    try:
        data = base64.b64decode(encoded, validate=True)
    except binascii.Error as exc:
        raise SystemExit("assets/entry.png.b64 is not valid base64: %s" % exc)
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("bundled image is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit("bundled image is %d bytes, over the 1 MiB cap"
                         % len(data))
    # Width and height sit at fixed offsets in the PNG IHDR chunk.
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("bundled image is %dx%d, over the 1024x1024 cap"
                         % (width, height))
    return data


def main():
    data = read_image()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(data)
    print("wrote %s (%d bytes)" % (out_path, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
