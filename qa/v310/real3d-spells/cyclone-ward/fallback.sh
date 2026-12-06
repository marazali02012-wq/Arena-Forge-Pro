#!/usr/bin/env bash
set -euo pipefail
OPT=(ONLY=ally-1-4-740-preview QUICK=1 DENSE=1)
env "${OPT[@]}" node test.cjs old.html fall-stock
for m in NOGL LOSS FAIL; do
 env "${OPT[@]}" NEW=1 "$m=1" node test.cjs new-v4.html "fall-$m"
 python compare.py fall-stock/result.json "fall-$m/result.json"
done
