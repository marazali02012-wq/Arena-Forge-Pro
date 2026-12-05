#!/usr/bin/env bash
set -euo pipefail
base=$(realpath "$1")
v4=$(realpath "$2")
[[ $(sha256sum "$base" | cut -d ' ' -f1) == 82c96d145087ac0b173919534922833533f32f9d96f6619ac6af79d20cbbb5fa ]]
[[ $(sha256sum "$v4" | cut -d ' ' -f1) == 4fea9957e9e315357b0ff9ec31e3831a05c69c1a69534a6f89b634536a2c0148 ]]
# Run in this evidence folder, with B pointing to Chromium and NODE_PATH to Playwright.
for side in base v4; do
 if [[ $side == base ]]; then src=$base; else src=$v4; fi
 node test.cjs "$src" "/tmp/m21-$side-full"
 LITE=1 node test.cjs "$src" "/tmp/m21-$side-lite"
 for mode in normal stun none self strong break;do CANCEL="$mode" node test.cjs "$src" "/tmp/m21-$side-$mode";done
 node entry.cjs "$src" "/tmp/m21-$side-entry"
 RECORD=1 TEASER=1 node test.cjs "$src" "/tmp/m21-$side-movie"
 CANCEL=normal RECORD=1 SINGLE=1 node test.cjs "$src" "/tmp/m21-$side-basic"
done
python compare.py
python compare-entry.py
