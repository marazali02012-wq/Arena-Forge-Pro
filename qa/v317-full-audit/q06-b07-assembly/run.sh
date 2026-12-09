#!/bin/bash
set -eu
cd "$(dirname "$0")"
export CHROME="${CHROME:-/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell}"
for w in 740 800; do (
 p="$w"
 python -u ../q06-hit-truth/run.py candidate.html "hit-$p" "$p" >"hit-$p.log" 2>&1 && c=0 || c=$?
 echo "$c" >"hit-$p.exit"
 python -u ../b07-result-replay/run.py candidate.html "replay-$p" natural "$p" >"replay-$p.log" 2>&1 && c=0 || c=$?
 echo "$c" >"replay-$p.exit"
) & done
wait
