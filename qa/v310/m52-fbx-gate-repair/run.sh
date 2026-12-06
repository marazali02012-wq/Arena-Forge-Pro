#!/usr/bin/env bash
set -euo pipefail
h=$(cd "$(dirname "$0")" && pwd); old=$(realpath "$1"); out=$(realpath -m "$2")
mkdir -p "$out"
node --check "$h/repair.js"; node --check "$h/matrix.cjs"
python "$h/patch.py" "$old" "$out/candidate.html"
for m in stock new; do
 f="$old"; [[ $m == stock ]] || f="$out/candidate.html"
 FAST=1 node "$h/matrix.cjs" "$f" "$out/fast-$m"
 EXTRA=1 node "$h/matrix.cjs" "$f" "$out/film-$m"
 EDGE=1 node "$h/matrix.cjs" "$f" "$out/edge-$m"
 EXTRAS_ONLY=1 node "$h/matrix.cjs" "$f" "$out/absorb-$m"
done
python "$h/compare.py" "$out/fast-stock/results.json" "$out/fast-new/results.json" --mechanics-only
python "$h/compare.py" "$out/film-stock/results.json" "$out/film-new/results.json"
python "$h/compare.py" "$out/edge-stock/results.json" "$out/edge-new/results.json"
python "$h/compare.py" "$out/absorb-stock/results.json" "$out/absorb-new/results.json"
python "$h/video.py" "$out" film-new
ffmpeg -v error -i "$out/Arena_M52_Kapi_Tamiri.mp4" -f null -
