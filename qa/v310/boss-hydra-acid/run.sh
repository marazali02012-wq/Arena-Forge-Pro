#!/usr/bin/env bash
set -euo pipefail
# Provide an exact previous candidate and working Playwright (B=chromium path, NODE_PATH=playwright modules).
here=$(cd "$(dirname "$0")" && pwd)
base=$(realpath "$1"); work=$(realpath -m "$2"); mkdir -p "$work"
cd "$work"
python "$here/patch.py" "$base" candidate.html
LOW=0 NEW=0 MOVIE=1 node "$here/test.cjs" "$base" base-normal
LOW=0 NEW=1 MOVIE=1 node "$here/test.cjs" candidate.html new-normal
LOW=1 NEW=0 node "$here/test.cjs" "$base" base-low
LOW=1 NEW=1 node "$here/test.cjs" candidate.html new-low
python "$here/compare.py" > COMPARE.json
