#!/usr/bin/env python3
"""Ship the finished front page for Saturday 5 December 2026.

The picture itself (entry.png, 1024x1024, under 1 MiB) is drawn beforehand
and committed beside this program. All this program does, using only the
Python standard library, is place those exact bytes at
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png) so the grader,
which installs nothing and has no network, gets a byte-identical copy on
every run. A quick sanity pass walks the PNG chunk by chunk, checks every
chunk's CRC, and refuses a file that is not a PNG, is over the size limit,
or lacks its closing marker, instead of shipping a broken image.
"""

import binascii
import hashlib
import os
import struct

LIMIT = 1048576
MAGIC = b"\x89PNG\r\n\x1a\n"
CLOSER = b"IEND"


def load_picture():
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "entry.png"), "rb") as handle:
        return handle.read()


def sanity(data):
    if len(data) > LIMIT:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if not data.startswith(MAGIC):
        raise SystemExit("entry.png is not a PNG file")
    if CLOSER not in data[-16:]:
        raise SystemExit("entry.png has no IEND marker near its end")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        raise SystemExit("entry.png is %dx%d, over the 1024x1024 limit" % (width, height))
    # Walk the PNG chunk by chunk and verify every chunk's CRC, so a
    # truncated or corrupted file is refused instead of shipped.
    pos = len(MAGIC)
    seen_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            raise SystemExit("entry.png ends mid-chunk at offset %d" % pos)
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise SystemExit("chunk %s overruns entry.png" % ctype.decode("latin-1"))
        want_crc = struct.unpack(">I", data[end - 4:end])[0]
        got_crc = binascii.crc32(ctype + data[pos + 8:pos + 8 + length]) & 0xFFFFFFFF
        if got_crc != want_crc:
            raise SystemExit("chunk %s has a bad CRC" % ctype.decode("latin-1"))
        if ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                raise SystemExit("trailing bytes after IEND chunk")
            break
        pos = end
    if not seen_iend:
        raise SystemExit("entry.png has no IEND chunk")


def main():
    picture = load_picture()
    sanity(picture)

    target_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(picture)
    os.chmod(target, 0o644)

    with open(target, "rb") as handle:
        shipped = handle.read()
    want = hashlib.sha256(picture).hexdigest()
    got = hashlib.sha256(shipped).hexdigest()
    if got != want:
        raise SystemExit("copied entry.png does not match the committed one")
    print("wrote %s (%d bytes, sha256 %s)" % (target, len(shipped), got[:16]))


if __name__ == "__main__":
    main()
