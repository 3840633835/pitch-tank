#!/usr/bin/env python3
"""SnoozeLight pitch-tank entry.

Reads the one-line pitch from entry.txt beside this script, enforces the
1-200 character gate, and copies it byte-for-byte into the output dir.
Stdlib only; deterministic; no clock, no randomness, no chmod anywhere.
"""

import os
import sys
from pathlib import Path


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    here = Path(__file__).resolve().parent
    source_path = here / "entry.txt"
    try:
        source_bytes = source_path.read_bytes()
    except OSError as exc:
        fail(f"cannot read {source_path}: {exc}")

    try:
        text = source_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"entry.txt is not valid UTF-8: {exc}")

    length = len(text)
    if length < 1 or length > 200:
        fail(f"pitch is {length} characters; must be 1-200")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        fail(f"cannot create output dir {out_dir}: {exc}")

    dest_path = out_dir / "entry.txt"
    try:
        dest_path.write_bytes(source_bytes)
    except OSError as exc:
        fail(f"cannot write {dest_path}: {exc}")

    try:
        written = dest_path.read_bytes()
    except OSError as exc:
        fail(f"cannot read back {dest_path}: {exc}")

    if written != source_bytes:
        fail(f"output mismatch: {dest_path} differs from source")

    print(f"wrote {len(source_bytes)} bytes to {dest_path}")


if __name__ == "__main__":
    main()
