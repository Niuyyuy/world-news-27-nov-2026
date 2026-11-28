#!/usr/bin/env python3
"""Ship the reviewed front page for Friday 27 November 2026.

Takes the entry.png that lives in this repository and copies it into
the directory make.fun hands us (MAKEFUN_OUTPUT_DIR, or /output when
the variable is absent), after proving it is a whole 1024x1024 PNG
under the 1 MiB cap. Standard library only, no network, no random
choices: the published copy is checked byte for byte against the
shipped file, so repeated runs produce identical output.

Usage:
    python3 main.py            # publish entry.png to the output dir
    python3 main.py --verify   # re-check a published copy, no rewrite
"""
import hashlib
import os
import struct
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
SHIPPED = os.path.join(BASE, "entry.png")
LIMIT = 1048576
SIDE = 1024


def digest_of(path):
    """SHA-256 of a file, streamed in 64 KiB blocks."""
    total = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            total.update(block)
    return total.hexdigest()


def png_dims(path):
    """(width, height) from a PNG's IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33:
        return None
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def inspect(path):
    """Validate the shipped image; return (bytes, sha256) or fail."""
    size = os.path.getsize(path)
    if size > LIMIT:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB cap" % size)
    dims = png_dims(path)
    if dims is None:
        raise SystemExit("entry.png is not a PNG file")
    if dims != (SIDE, SIDE):
        raise SystemExit("entry.png is %dx%d, want 1024x1024" % dims)
    return size, digest_of(path)


def destination():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def publish():
    size, want = inspect(SHIPPED)
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.png")
    with open(SHIPPED, "rb") as src, open(target, "wb") as dst:
        for block in iter(lambda: src.read(65536), b""):
            dst.write(block)
    got = digest_of(target)
    if got != want:
        raise SystemExit("copy mismatch: %s != %s" % (got, want))
    print("published %s (%d bytes, sha256 %s)" % (target, size, want))


def recheck():
    size, want = inspect(SHIPPED)
    target = os.path.join(destination(), "entry.png")
    if not os.path.exists(target):
        raise SystemExit("no published copy at %s" % target)
    got = digest_of(target)
    if got != want:
        raise SystemExit("published copy differs from entry.png")
    print("verified %s (%d bytes, sha256 %s)" % (target, size, want))


def run(argv):
    if "--verify" in argv:
        recheck()
    else:
        publish()
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
