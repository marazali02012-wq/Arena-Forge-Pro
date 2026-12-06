#!/usr/bin/env bash
set -euo pipefail
base=${1:-old.html}; new=${2:-v3.html}; kind=${3:?nogl, loss or fail}
key=ally-1-7-740-mixed
case "$kind" in
 nogl)
    NOGL=1 DENSE=1 QUICK=1 ONLY="$key" node test.cjs "$base" base-native-nogl
    NOGL=1 DENSE=1 QUICK=1 NEW=1 ONLY="$key" node test.cjs "$new" new-native-nogl
    python3 compare.py base-native-nogl new-native-nogl;;
 loss)
    DENSE=1 QUICK=1 ONLY="$key" node test.cjs "$base" base-native-loss
    LOSS=1 QUICK=1 NEW=1 ONLY="$key" node test.cjs "$new" new-native-loss
    python3 compare.py base-native-loss new-native-loss;;
 fail)
    DENSE=1 QUICK=1 ONLY="$key" node test.cjs "$base" base-native-fail
    FAIL=1 QUICK=1 NEW=1 ONLY="$key" node test.cjs "$new" new-native-fail
    python3 compare.py base-native-fail new-native-fail;;
 fail-out)
    DENSE=1 QUICK=1 ONLY="$key" node test.cjs "$base" base-native-fail-out
    FAIL=1 FAIL_OUT=1 QUICK=1 NEW=1 ONLY="$key" node test.cjs "$new" new-native-fail-out
    python3 compare.py base-native-fail-out new-native-fail-out;;
 *) exit 41;;
esac
