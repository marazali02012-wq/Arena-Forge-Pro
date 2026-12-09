#!/bin/bash
set -eu
cd "$(dirname "$0")"
export CHROME="${CHROME:-/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell}"
for w in 740 800; do (
 python -u test.py ../q06-b07-assembly/candidate.html "sky-$w" natural "$w" >"sky-$w.log" 2>&1 && c=0 || c=$?
 echo "$c" >"sky-$w.exit"
) & done
wait
