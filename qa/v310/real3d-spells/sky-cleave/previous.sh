#!/usr/bin/env bash
set -euo pipefail
base=${1:-old.html}; new=${2:-v3.html}; f=${3:?name}
case "$f" in
 soul-ash) key=ally-1-7-740-mixed; extra=(QUICK=1);;
 lava-surge) key=ally-1-7-740-mixed; extra=();;
 ash-ring) key=ally-1-7-740-meteor; extra=(QUICK=1);;
 red-tail) key=ally-1-7-740-preview; extra=(SMOKE=1);;
 storm-hammer) key=enemy-2-7-800-prior; extra=();;
 *) exit 42;;
esac
test="prior-$f.cjs"; if [[ ! -f "$test" ]]; then test="../$f/test.cjs";fi
env NEW=1 ONLY="$key" "${extra[@]}" node "$test" "$base" "prior-base-$f"
env NEW=1 ONLY="$key" "${extra[@]}" node "$test" "$new" "prior-new-$f"
cmp "prior-base-$f/result.json" "prior-new-$f/result.json"
printf 'EXACT %s %s\n' "$f" "$key"
