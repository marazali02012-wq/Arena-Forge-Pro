#!/bin/sh
set -eu
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright module path}"
base="$(realpath "${1:?Exact three-spell pilot HTML}")"
python patch.py "$base" new.html
python patch.py "$base" red.html --red
python patch.py "$base" disabled.html --disabled
python syntax.py new.html >SYNTAX.log
python scope.py "$base" new.html
for v in old new;do
 if [ "$v" = new ];then p=new.html;n=1;else p="$base";n=0;fi
 NEW=$n MOVIE=1 CAPTURE=ally-1-7-740-preview node test.cjs "$p" "normal-$v"
 LOW=1 NEW=$n MOVIE=1 QUICK=1 CAPTURE=enemy-1-7-800-preview node test.cjs "$p" "low-$v"
done
if NEW=1 SMOKE=1 ONLY=ally-1-7-740-preview node test.cjs red.html red >RED.log 2>&1;then exit 1;fi
grep -F crest RED.log >/dev/null
SMOKE=1 MOVIE=1 QUICK=1 ONLY=ally-1-7-740-preview node test.cjs "$base" fallback-base >FALLBACK-BASE.log
SMOKE=1 NEW=1 BROKEN=1 MOVIE=1 QUICK=1 ONLY=ally-1-7-740-preview node test.cjs disabled.html fallback >FALLBACK.log
SMOKE=1 NEW=1 LOSS=1 MOVIE=1 ONLY=ally-1-7-740-preview node test.cjs new.html loss >LOSS.log
NEW=1 ONLY=ally-1-7-740-preview node ../storm-hammer/test.cjs "$base" hammer-base >HAMMER-BASE.log
NEW=1 ONLY=ally-1-7-740-preview node ../storm-hammer/test.cjs new.html hammer-new >HAMMER-NEW.log
NEW=1 SMOKE=1 ONLY=ally-1-7-740-wind node ../ember-oath/test.cjs "$base" prior-base >PRIOR-BASE.log
NEW=1 SMOKE=1 ONLY=ally-1-7-740-wind node ../ember-oath/test.cjs new.html prior-new >PRIOR-NEW.log
python compare.py >COMPARE.json
python proof.py
