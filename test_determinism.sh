#!/usr/bin/env bash
# Determinism check: run main.py twice into two different temp dirs and
# confirm the outputs are byte-identical.
set -euo pipefail

cd "$(dirname "$0")"

first_dir="$(mktemp -d /tmp/pitch-tank-determinism-a.XXXXXX)"
second_dir="$(mktemp -d /tmp/pitch-tank-determinism-b.XXXXXX)"
trap 'rm -rf "$first_dir" "$second_dir"' EXIT

MAKEFUN_OUTPUT_DIR="$first_dir" python3 main.py
MAKEFUN_OUTPUT_DIR="$second_dir" python3 main.py

cmp "$first_dir/entry.txt" "$second_dir/entry.txt"
echo "determinism OK"
