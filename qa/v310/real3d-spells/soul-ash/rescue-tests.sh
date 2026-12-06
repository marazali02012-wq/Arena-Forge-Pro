#!/usr/bin/env bash
set -euo pipefail
base=${1:-old.html}; new=${2:-v3.html}; kind=${3:?scenario}
key=ally-1-7-740-mixed
case "$kind" in
 nogl)
    NOGL=1 DENSE=1 QUICK=1 ONLY="$key" node test.cjs "$base" BASE-NATIVE-nogl
    NOGL=1 DENSE=1 QUICK=1 NEW=1 ONLY="$key" node test.cjs "$new" V3-NATIVE-nogl
    python3 compare.py BASE-NATIVE-nogl V3-NATIVE-nogl;;
 loss)
    DENSE=1 QUICK=1 ONLY="$key" node test.cjs "$base" BASE-NATIVE
    LOSS=1 QUICK=1 NEW=1 ONLY="$key" node test.cjs "$new" V3-NATIVE-loss
    python3 compare.py BASE-NATIVE V3-NATIVE-loss;;
 fail)
    DENSE=1 QUICK=1 ONLY="$key" node test.cjs "$base" BASE-FAIL
    FAIL=1 QUICK=1 NEW=1 ONLY="$key" node test.cjs "$new" V3-NATIVE-fail
    python3 compare.py BASE-FAIL V3-NATIVE-fail;;
 *) exit 45;;
esac
