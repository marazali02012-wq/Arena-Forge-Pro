#!/usr/bin/env bash
set -euo pipefail
h=$(cd "$(dirname "$0")" && pwd)
old=$(realpath "$1"); out=$(realpath -m "$2"); mkdir -p "$out"
node --check "$h/kor.js"; node --check "$h/matrix.cjs"
python "$h/patch.py" "$old" "$out/candidate.html"
for type in stock new; do
 src="$old"; [[ "$type" != new ]] || src="$out/candidate.html"
 FAST=1 QUICK=1 node "$h/matrix.cjs" "$src" "$out/fast-$type"
 EXTRA=1 node "$h/matrix.cjs" "$src" "$out/movie-$type"
done
python "$h/compare.py" "$out/fast-stock/results.json" "$out/fast-new/results.json" --mechanics-only
python "$h/compare.py" "$out/movie-stock/results.json" "$out/movie-new/results.json"
python "$h/video.py" "$out"
ffmpeg -v error -i "$out/Arena_M41_Kor_Cemberi.mp4" -f null -
