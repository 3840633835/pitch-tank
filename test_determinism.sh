#!/bin/sh
# Determinism check: two runs must produce byte-identical output.
set -e
cd "$(dirname "$0")"
rm -rf /tmp/pitch-out1 /tmp/pitch-out2
MAKEFUN_OUTPUT_DIR=/tmp/pitch-out1 python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=/tmp/pitch-out2 python3 -P -s main.py
cmp /tmp/pitch-out1/entry.txt /tmp/pitch-out2/entry.txt
cmp /tmp/pitch-out1/entry.txt entry.txt
echo "determinism OK"
