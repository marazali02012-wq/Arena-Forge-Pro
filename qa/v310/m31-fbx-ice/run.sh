#!/usr/bin/env bash
set -euo pipefail
h=$(cd "$(dirname "$0")" && pwd)
old=$(realpath "$1"); dest=$(realpath -m "$2"); mkdir -p "$dest"
node --check "$h/ice.js"; node --check "$h/matrix.cjs"
python "$h/patch.py" "$old" "$dest/candidate.html"
FAST=1 node "$h/matrix.cjs" "$old" "$dest/batch-stock"
FAST=1 node "$h/matrix.cjs" "$dest/candidate.html" "$dest/batch-new"
python "$h/compare.py" "$dest/batch-stock/results.json" "$dest/batch-new/results.json" --mechanics-only
EXTRA=1 node "$h/matrix.cjs" "$old" "$dest/movie-stock"
EXTRA=1 node "$h/matrix.cjs" "$dest/candidate.html" "$dest/movie-new"
python "$h/compare.py" "$dest/movie-stock/results.json" "$dest/movie-new/results.json"
python "$h/video.py" "$dest"
ffmpeg -v error -i "$dest/Arena_M31_Kirilgan_Buz.mp4" -f null -
