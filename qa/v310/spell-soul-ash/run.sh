#!/usr/bin/env bash
set -euo pipefail
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright module path}"
base="$(realpath "${1:?Exact b165112 HTML}")"
python patch.py "$base" new.html
python patch.py "$base" red.html --red
python patch.py "$base" broken.html --broken
python syntax.py new.html > SYNTAX.log
for v in old new; do
 if [[ $v == new ]]; then isnew=1; f=new.html; proof=candidate-review; else isnew=0; f="$base"; proof=baseline-review; fi
 NEW=$isnew node test.cjs "$f" "normal-$v"
 LOW=1 NEW=$isnew MOVIE=1 QUICK=1 CAPTURE=dual node test.cjs "$f" "low-$v"
 NEW=$isnew MOVIE=1 CAPTURE=ally-1-4-740-plain ONLY=ally-1-4-740-plain node test.cjs "$f" "video-$v"
 mkdir -p "$proof"; cp "video-$v"/ally-*.png "$proof"/
done
if NEW=1 ONLY=ally-1-4-740-plain node test.cjs red.html red > RED.log 2>&1; then exit 1; fi
grep -F 'stamps' RED.log > /dev/null
NEW=1 BROKEN=1 ONLY=ally-1-4-740-plain node test.cjs broken.html broken > BROKEN.log
python compare.py > COMPARE.json
python proof.py --clip
ffmpeg -hide_banner -loglevel error -y -framerate 12.5 -i clip/%03d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart Can-Kullesmesi-onizleme.mp4
