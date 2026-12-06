#!/usr/bin/env bash
set -euo pipefail
: "${B:?Chromium executable path}"
: "${NODE_PATH:?Path containing Playwright}"
base="$(realpath "${1:?Exact e111c255 HTML}")"
python3 patch.py "$base" new.html
python3 patch.py "$base" red.html --red
python3 patch.py "$base" broken.html --broken
python3 syntax.py new.html > SYNTAX.log
for q in normal low; do
 [[ $q == low ]] && low=1 || low=0
 for v in old new; do
  [[ $v == new ]] && new=1 && f=new.html || { new=0; f="$base"; }
  LOW=$low MOVIE=$low CAPTURE=dual NEW=$new node test.cjs "$f" "$q-$v"
  if [[ $q == normal ]]; then
   LOW=0 MOVIE=1 NEW=$new ONLY=ally-1-4-740-plain node test.cjs "$f" "proof-$v"
   cp "proof-$v"/ally-*.png "$q-$v"/
  fi
 done
done
if NEW=1 ONLY=ally-0-1-740-plain node test.cjs red.html red > RED.log 2>&1; then exit 1; fi
grep -F 'stamps' RED.log > /dev/null
NEW=1 BROKEN=1 ONLY=ally-0-1-740-plain node test.cjs broken.html broken > BROKEN.log
python3 compare.py > COMPARE.json
python3 proof.py --clip
ffmpeg -hide_banner -loglevel error -y -framerate 12.5 -i clip/%03d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart Alev-Geri-Tepmesi-onizleme.mp4
