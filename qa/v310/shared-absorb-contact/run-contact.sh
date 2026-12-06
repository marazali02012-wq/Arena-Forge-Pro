#!/usr/bin/env bash
set -euo pipefail
p=$(cd "$(dirname "$0")" && pwd); base="$1"; out="$2"; mkdir -p "$out"
python "$p/patch-absorb.py" "$base" "$out/candidate.html"
for low in 0 1; do
 LOW=$low ONE=va_wind node "$p/spell-smoke.cjs" "$base" "$out/stock-$low"
 LOW=$low ONE=va_wind CANDIDATE=1 node "$p/spell-smoke.cjs" "$out/candidate.html" "$out/new-$low"
 python "$p/compare.py" "$out/stock-$low" "$out/new-$low" "$out/proof-$low"
done
ffmpeg -nostdin -loglevel error -y -framerate 9 -i "$out/proof-0/%03d.jpg" -vf format=yuv420p -c:v libx264 -movflags +faststart "$out/Kalkan Teması.mp4"
ffmpeg -v error -i "$out/Kalkan Teması.mp4" -f null -
