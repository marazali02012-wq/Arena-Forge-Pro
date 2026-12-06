#!/usr/bin/env bash
set -euo pipefail
OPT=(ONLY=ally-1-1-740-preview QUICK=1 DENSE=1)
env "${OPT[@]}" node test.cjs old.html fall-stock
for mode in NOGL LOSS FAIL; do
 env "${OPT[@]}" NEW=1 "$mode=1" node test.cjs new.html "fall-$mode"
 python compare.py fall-stock/result.json "fall-$mode/result.json"
done
