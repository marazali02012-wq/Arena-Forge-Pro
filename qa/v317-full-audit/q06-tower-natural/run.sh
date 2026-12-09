#!/bin/bash
set -u
cd /workspace/shared/afp-b04
export CHROME=/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell
for w in 740 800; do (
  python -u q06-tower-natural/test.py q06-boss-contact/candidate-v2.html q06-tower-natural/after-$w natural "$w" >q06-tower-natural/after-$w.log 2>&1
  echo $? >q06-tower-natural/after-$w.exit
) & done
wait
