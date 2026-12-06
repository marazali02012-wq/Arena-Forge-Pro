#!/usr/bin/env bash
set -euo pipefail
# B and NODE_PATH must point to Chromium and Playwright.
[[ $# == 2 ]]
ROOT=$(cd "$(dirname "$0")" && pwd)
OLD=$(realpath "$1"); OUT=$(realpath -m "$2"); M="$ROOT/../m30-fbx-fire"
mkdir -p "$OUT"
python "$M/patch.py" "$OLD" "$OUT/v3.html"
python "$ROOT/patch.py" "$OUT/v3.html" "$OUT/v5.html"
python "$ROOT/scope.py" "$OUT/v3.html" "$OUT/v5.html"
for pair in "stock $OLD" "v3 $OUT/v3.html" "v5 $OUT/v5.html"; do
 n=${pair%% *};f=${pair#* }
 node "$M/matrix.cjs" "$f" "$OUT/$n"
 if [[ $n != v3 ]];then EXTRA=1 node "$M/matrix.cjs" "$f" "$OUT/$n-long"; fi
done
python "$M/compare.py" "$OUT/stock/results.json" "$OUT/v5/results.json" "$OUT/compare.json"
python "$M/extra.py" "$OUT/stock-long/results.json" "$OUT/v5-long/results.json"
python "$ROOT/video.py" "$OUT/stock" "$OUT/v3" "$OUT/v5" "$OUT/visual.mp4"
ffmpeg -v error -i "$OUT/visual.mp4" -f null -
