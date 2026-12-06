#!/usr/bin/env bash
# B and NODE_PATH must point to an installed Chromium and Playwright.
set -euo pipefail
[[ $# == 2 ]]
HERE=$(cd "$(dirname "$0")" && pwd)
old=$(realpath "$1"); out=$(realpath -m "$2")
mkdir -p "$out"
python "$HERE/patch.py" "$old" "$out/candidate.html"
node --check "$HERE/fire.js"
node --check "$HERE/matrix.cjs"
python "$HERE/scope.py" "$old" "$out/candidate.html"
node "$HERE/matrix.cjs" "$old" "$out/stock"
node "$HERE/matrix.cjs" "$out/candidate.html" "$out/new"
python "$HERE/compare.py" "$out/stock/results.json" "$out/new/results.json" "$out/compare.json"
EXTRA=1 node "$HERE/matrix.cjs" "$old" "$out/long-stock"
EXTRA=1 node "$HERE/matrix.cjs" "$out/candidate.html" "$out/long-new"
python "$HERE/extra.py" "$out/long-stock/results.json" "$out/long-new/results.json"
python "$HERE/video.py" "$out/visual.mp4" "$out"
ffmpeg -v error -i "$out/visual.mp4" -f null -
