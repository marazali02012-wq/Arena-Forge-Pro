#!/usr/bin/env bash
set -euo pipefail
d="$(cd "$(dirname "$0")" && pwd)"
test -n "${CHROMIUM:-}" 
base="$1"
out="$2"
mkdir -p "$out"
python "$d/apply.py" "$base" "$out/candidate.html"
EXPECT_FBX=0 FRAMES=1 python "$d/verify.py" "$base" "$d/fixture.js" "$out/before"
FRAMES=1 python "$d/verify.py" "$out/candidate.html" "$d/fixture.js" "$out/after"
python "$d/compare.py" "$out/before/checks.json" "$out/after/checks.json" >"$out/SONUC.json"
python "$d/video.py" "$out/before" "$out/after" "$out/Orman_Okcusu_FBX_Once_Sonra.mp4"
ffmpeg -v error -i "$out/Orman_Okcusu_FBX_Once_Sonra.mp4" -f null -
cat "$out/SONUC.json"
