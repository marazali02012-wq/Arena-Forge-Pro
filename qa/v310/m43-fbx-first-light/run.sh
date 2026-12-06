#!/usr/bin/env bash
set -euo pipefail
h=$(cd "$(dirname "$0")" && pwd); old=$(realpath "$1"); out=$(realpath -m "$2")
mkdir -p "$out"
node --check "$h/light.js"; node --check "$h/matrix.cjs"
python "$h/patch.py" "$old" "$out/candidate-v2.html"
for m in stock new; do
 f="$old"; [[ $m == stock ]] || f="$out/candidate-v2.html"
 FAST=1 node "$h/matrix.cjs" "$f" "$out/fast-$m"
 if [[ $m == stock ]]; then dir=stock; else dir=movie-new; fi
 EXTRA=1 node "$h/matrix.cjs" "$f" "$out/$dir"
 EDGE=1 node "$h/matrix.cjs" "$f" "$out/edge-$m"
 DEATH=1 FAST=1 node "$h/matrix.cjs" "$f" "$out/death-$m"
done
python "$h/compare.py" "$out/fast-stock/results.json" "$out/fast-new/results.json" --mechanics-only
python "$h/compare.py" "$out/stock/results.json" "$out/movie-new/results.json"
python "$h/compare.py" "$out/edge-stock/results.json" "$out/edge-new/results.json"
python "$h/compare.py" "$out/death-stock/results.json" "$out/death-new/results.json" --mechanics-only --real-death
python "$h/video.py" "$out"
ffmpeg -v error -i "$out/Arena_M43_Ilk_Isik.mp4" -f null -
