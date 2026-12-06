#!/usr/bin/env bash
set -euo pipefail
: "${B:?Set the Chromium binary}" "${NODE_PATH:?Set the Playwright module directory}"
cd "$(dirname "$0")"
base="$(realpath "$1")"
out="$(realpath -m "$2")"
mkdir -p "$out"
python patch.py "$base" "$out/candidate.html"
for mode in normal low; do
    v=0; [ "$mode" != low ] || v=1
    LOW="$v" node test.cjs "$base" "$out/before/$mode"
    LOW="$v" NEW=1 node test.cjs "$out/candidate.html" "$out/after/$mode"
done
python compare.py "$out/before" "$out/after" "$out/COMPARE.json"
