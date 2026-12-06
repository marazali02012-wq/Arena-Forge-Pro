#!/usr/bin/env bash
set -euo pipefail
export CAND="${CAND:-new.html}"
export ONLY=ally-1-4-740-preview
# NOGL candidate and stock both take the regular sampled trace.
node test.cjs old.html fall-stock
NEW=1 NOGL=1 node test.cjs "$CAND" fall-nogl
python compare.py fall-stock/result.json fall-nogl/result.json

DENSE=1 node test.cjs old.html fall-stock-dense
for opt in LOSS FAIL;do
 env NEW=1 "${opt}=1" node test.cjs "$CAND" "fall-$opt"
 python compare.py fall-stock-dense/result.json "fall-$opt/result.json"
done
