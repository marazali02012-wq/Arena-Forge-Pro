#!/usr/bin/env bash
set -euo pipefail
# Run from this evidence folder. B and NODE_PATH point to Chromium and Playwright.
base=$(realpath "$1")
final=$(realpath "$2")
[[ $(sha256sum "$base" | cut -d ' ' -f1) == 52c6a9af54fe575878a0781c71f0b09989e7ed936a87a8c156fb53bc169ff2f5 ]]
[[ $(sha256sum "$final" | cut -d ' ' -f1) == 82c96d145087ac0b173919534922833533f32f9d96f6619ac6af79d20cbbb5fa ]]
for side in base final; do
 if [[ $side == base ]];then src=$base;else src=$final;fi
 node test.cjs "$src" "/tmp/m20-$side-full"
 LITE=1 node test.cjs "$src" "/tmp/m20-$side-lite"
 for kind in normal stun outside boss barrier;do CANCEL="$kind" node test.cjs "$src" "/tmp/m20-$side-$kind";done
 node entry.cjs "$src" "/tmp/m20-$side-entry"
 RECORD=1 TEASER=1 node test.cjs "$src" "/tmp/m20-$side-movie"
 CANCEL=normal RECORD=1 SINGLE=1 node test.cjs "$src" "/tmp/m20-$side-basic"
done
python compare.py
python compare-entry.py
