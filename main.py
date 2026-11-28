#!/usr/bin/env python3
"""Publish the reviewed front page for Friday 27 November 2026.

Copies the entry.png that ships in this repository into the output
directory make.fun gives us (MAKEFUN_OUTPUT_DIR, else /output), after
checking it is a whole 1024x1024 PNG under 1 MiB. Standard library
only, no network, no randomness: the copy is verified byte for byte
against the shipped file, so two runs write identical output.

Usage:
    python3 main.py            # write /output/entry.png (or $MAKEFUN_OUTPUT_DIR)
    python3 main.py --verify   # re-check a published copy, do not rewrite
"""
import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
WANT_W, WANT_H = 1024, 1024


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_png_size(path):
    """Return (width, height) from a PNG header, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def check_image(path):
    """Validate the shipped image; return (size, sha256) or raise."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB cap" % size)
    dims = read_png_size(path)
    if dims is None:
        raise SystemExit("entry.png is not a PNG file")
    if dims != (WANT_W, WANT_H):
        raise SystemExit("entry.png is %dx%d, want 1024x1024" % dims)
    return size, sha256_of(path)


def out_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def publish():
    size, digest = check_image(SOURCE)
    target_dir = out_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(SOURCE, "rb") as src, open(target, "wb") as dst:
        for chunk in iter(lambda: src.read(65536), b""):
            dst.write(chunk)
    got = sha256_of(target)
    if got != digest:
        raise SystemExit("copy mismatch: %s != %s" % (got, digest))
    print("published %s (%d bytes, sha256 %s)" % (target, size, digest))


def verify():
    size, digest = check_image(SOURCE)
    target = os.path.join(out_dir(), "entry.png")
    if not os.path.exists(target):
        raise SystemExit("no published copy at %s" % target)
    got = sha256_of(target)
    if got != digest:
        raise SystemExit("published copy differs from entry.png")
    print("verified %s (%d bytes, sha256 %s)" % (target, size, digest))


def main(argv):
    if "--verify" in argv:
        verify()
    else:
        publish()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
