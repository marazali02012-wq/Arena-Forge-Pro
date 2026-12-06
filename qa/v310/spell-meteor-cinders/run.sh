#!/bin/sh
set -eu
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright module path}"
base="$(realpath "${1:?Exact 6c79b7e HTML}")"
python patch.py "$base" new.html
python patch.py "$base" red.html --red
python patch.py "$base" broken.html --broken
python syntax.py new.html > SYNTAX.log
MOVIE=1 QUICK=1 ONLY=ally-1-4-740-plain CAPTURE=plain node test.cjs "$base" baseline
for v in old new;do
 if [ "$v" = new ];then f=new.html;n=1; else f="$base";n=0;fi
 NEW=$n MOVIE=$n QUICK=1 CAPTURE=ally-1-4-740-plain node test.cjs "$f" "normal-$v"
 LOW=1 NEW=$n MOVIE=1 QUICK=1 CAPTURE=dual node test.cjs "$f" "low-$v"
 NEW=$n MOVIE=1 CAPTURE=plain ONLY=ally-1-4-740-plain node test.cjs "$f" "video-$v"
done
if NEW=1 ONLY=ally-1-4-740-plain node test.cjs red.html red > RED.log 2>&1;then exit 1;fi
grep -F 'stamps' RED.log >/dev/null
NEW=1 BROKEN=1 ONLY=ally-1-4-740-plain node test.cjs broken.html broken > BROKEN.log
python compare.py > COMPARE.json
python proof.py --clip
ffmpeg -hide_banner -loglevel error -y -framerate 12.5 -i clip/%03d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart Kizil-Kuyruk-onizleme.mp4
