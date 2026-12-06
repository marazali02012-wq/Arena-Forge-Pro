#!/usr/bin/env bash
set -euo pipefail
h=$(cd "$(dirname "$0")" && pwd)
old=$(realpath "$1"); dest=$(realpath -m "$2"); mkdir -p "$dest"
node --check "$h/spear.js"; node --check "$h/matrix.cjs"
python "$h/patch.py" "$old" "$dest/candidate.html"
FAST=1 node "$h/matrix.cjs" "$old" "$dest/fast-stock"
FAST=1 node "$h/matrix.cjs" "$dest/candidate.html" "$dest/fast-new"
python "$h/compare.py" "$dest/fast-stock/results.json" "$dest/fast-new/results.json" --mechanics-only
EXTRA=1 node "$h/matrix.cjs" "$old" "$dest/movie-stock"
EXTRA=1 node "$h/matrix.cjs" "$dest/candidate.html" "$dest/movie-new"
python "$h/compare.py" "$dest/movie-stock/results.json" "$dest/movie-new/results.json"
EDGE=1 node "$h/matrix.cjs" "$old" "$dest/edge-stock"
EDGE=1 node "$h/matrix.cjs" "$dest/candidate.html" "$dest/edge-new"
python "$h/compare.py" "$dest/edge-stock/results.json" "$dest/edge-new/results.json"
python "$h/video.py" "$dest"
ffmpeg -v error -i "$dest/Arena_M38_Delen_Buz_Mizragi.mp4" -f null -
