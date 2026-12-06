#!/bin/sh
set -eu
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright module path}"
base="$(realpath "${1:?Exact 4ad91bf HTML}")"
python patch.py "$base" new.html
python patch.py "$base" red.html --red
python patch.py "$base" broken.html --broken
python syntax.py new.html > SYNTAX.log
python scope.py "$base" new.html
for v in old new; do
 if [ "$v" = new ]; then f=new.html;n=1; else f="$base";n=0; fi
 NEW=$n MOVIE=1 CAPTURE=740-dual node test.cjs "$f" "normal-$v"
 LOW=1 NEW=$n MOVIE=1 QUICK=1 CAPTURE=800-motion node test.cjs "$f" "low-$v"
done
if NEW=1 ONLY=ally-1-4-740-dual node test.cjs red.html red > RED.log 2>&1;then exit 1;fi
grep -F 'crest' RED.log >/dev/null
NEW=1 BROKEN=1 ONLY=ally-1-4-740-dual node test.cjs broken.html broken > BROKEN.log
python compare.py > COMPARE.json
python proof.py
