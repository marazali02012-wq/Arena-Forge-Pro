#!/usr/bin/env bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
base=$(realpath "$1"); mkdir -p "$2"; out=$(realpath "$2")
python "$D/patch.py" "$base" "$out/candidate.html"
node "$D/active-defense.cjs" "$out/candidate.html" "$out/defense-registry.json"
for i in 0 1; do
  movie=$((1-i))
  MOVIE=$movie LOW=$i node "$D/test.cjs" "$base" "$out/stock$i" >"$out/stock$i.log"
  MOVIE=$movie LOW=$i NEW=1 node "$D/test.cjs" "$out/candidate.html" "$out/fin$i" >"$out/fin$i.log"
done
python "$D/compare.py" "$out"
ffmpeg -v error -y -framerate 11 -i "$out/movie/%03d.jpg" -c:v libx264 -pix_fmt yuv420p -movflags +faststart "$out/Firtina-Siperi.mp4"
ffmpeg -v error -i "$out/Firtina-Siperi.mp4" -f null -
