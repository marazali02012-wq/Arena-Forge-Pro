#!/usr/bin/env bash
set -euo pipefail
base=${1:-old.html}; new=${2:-v3.html}; f=${3:?scenario}
case "$f" in
 lava-surge) key=ally-1-7-740-mixed; extra=();;
 ash-ring) key=ally-1-7-740-meteor; extra=(QUICK=1);;
 red-tail) key=ally-1-7-740-preview; extra=(SMOKE=1);;
 storm-hammer) key=enemy-2-7-800-prior; extra=();;
 *) exit 44 ;;
esac
tester="prior-$f.cjs"; if [[ ! -f "$tester" ]]; then tester="../$f/test.cjs"; fi
env NEW=1 ONLY="$key" "${extra[@]}" node "$tester" "$base" "prior-base-$f"
env NEW=1 ONLY="$key" "${extra[@]}" node "$tester" "$new" "prior-new-$f"
cmp "prior-base-$f/result.json" "prior-new-$f/result.json"
printf 'EXACT %s %s\n' "$f" "$key"
