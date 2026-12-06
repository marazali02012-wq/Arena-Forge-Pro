#!/usr/bin/env bash
# Requires Chromium B and Playwright NODE_PATH, Python/Pillow, FFmpeg.
set -euo pipefail
[[ $# == 2 ]]
S=$(cd "$(dirname "$0")" && pwd)
old=$(realpath "$1"); out=$(realpath -m "$2")
mkdir -p "$out"
p="$old"
for n in 29 28 27; do
 python "$S/../m$n-power-review/patch.py" "$p" "$out/a$n.html"
 p="$out/a$n.html"
done
for n in 29 28 27; do
 node "$S/$n-matrix.cjs" "$old" "$out/$n/old"
 node "$S/$n-matrix.cjs" "$out/a27.html" "$out/$n/new"
done
python "$S/verify.py" "$old" "$out"
python "$S/video.py" "$out" "$out/visual.mp4"
ffmpeg -v error -i "$out/visual.mp4" -f null -
