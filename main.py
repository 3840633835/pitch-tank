#!/usr/bin/env python3
"""Write the pitch-tank entry to the grader's output directory.

Reads entry.txt (shipped beside this file) and writes it byte-for-byte to
<output>/entry.txt, then reads the output back and verifies the bytes match.
"""
import os
import sys

ENTRY_NAME = "entry.txt"


def output_dir():
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, ENTRY_NAME), "rb") as f:
        data = f.read()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 200 or not text.strip():
        print("gate failed: entry must be 1-200 non-blank characters",
              file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, ENTRY_NAME)
    with open(out_path, "wb") as f:
        f.write(data)
    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        print("verify failed: output bytes differ", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
