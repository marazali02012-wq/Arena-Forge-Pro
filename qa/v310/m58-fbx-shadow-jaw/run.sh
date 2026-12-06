#!/usr/bin/env bash
set -euo pipefail
h=$(cd "$(dirname "$0")" && pwd); old=$(realpath "$1"); out=$(realpath -m "$2")
mkdir -p "$out"
node --check "$h/jaw.js"; node --check "$h/matrix.cjs"
python "$h/patch.py" "$old" "$out/v2.html"
for m in stock new; do
 f="$old"; [[ $m == stock ]] || f="$out/v2.html"
 FAST=1 node "$h/matrix.cjs" "$f" "$out/fast-$m"
 EXTRA=1 node "$h/matrix.cjs" "$f" "$out/movie-$m"
 EDGE=1 node "$h/matrix.cjs" "$f" "$out/edge-$m"
done
python "$h/compare.py" "$out/fast-stock/results.json" "$out/fast-new/results.json" --mechanics-only
python "$h/compare.py" "$out/movie-stock/results.json" "$out/movie-new/results.json"
python "$h/compare.py" "$out/edge-stock/results.json" "$out/edge-new/results.json"
python "$h/video.py" "$out"
ffmpeg -v error -i "$out/Arena_M58_Golge_Cenesi.mp4" -f null -
