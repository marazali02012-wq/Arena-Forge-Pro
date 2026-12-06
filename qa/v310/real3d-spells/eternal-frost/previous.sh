#!/usr/bin/env bash
set -euo pipefail
f=${1:?name}; base=${2:-old.html}; new=${3:-new.html}
case "$f" in
 ice-fracture) key=ally-1-4-740-preview; extra=();;
 frost-needles) key=ally-1-4-740-preview; extra=();;
 frost-wind) key=ally-1-4-740-preview; extra=();;
 root-quake) key=ally-1-1-740-preview; extra=();;
 root-pull) key=ally-1-4-740-preview; extra=(QUICK=1);;
 root-bond) key=ally-1-4-740-preview; extra=(QUICK=1);;
 branching-lightning) key=ally-1-4-740-preview; extra=(QUICK=1);;
 verdant-heal) key=ally-1-4-740-preview; extra=(QUICK=1);;
 cyclone-ward) key=ally-1-4-740-preview; extra=(QUICK=1);;
 sky-armor) key=ally-1-1-740-preview; extra=(QUICK=1);;
 sky-cleave) key=ally-1-7-740-preview; extra=(QUICK=1);;
 soul-ash) key=ally-1-7-740-mixed; extra=(QUICK=1);;
 lava-surge) key=ally-1-7-740-mixed; extra=();;
 ash-ring) key=ally-1-7-740-meteor; extra=(QUICK=1);;
 red-tail) key=ally-1-7-740-preview; extra=(SMOKE=1);;
 storm-hammer) key=enemy-2-7-800-prior; extra=();;
 wind-guard) key=ally-1-7-740-preview; extra=(QUICK=1);;
 ember-oath) key=ally-1-4-740-dual; extra=(SMOKE=1);;
 *) exit 42;;
esac
test="$f-test.cjs"; [[ -f "$test" ]] || test="../$f/test.cjs"
if [[ ! -s "prior-base-$f/result.json" ]]; then env NEW=1 ONLY="$key" "${extra[@]}" node "$test" "$base" "prior-base-$f"; fi
env NEW=1 ONLY="$key" "${extra[@]}" node "$test" "$new" "prior-v3-$f"
cmp "prior-base-$f/result.json" "prior-v3-$f/result.json"
printf 'EXACT %s %s\n' "$f" "$key"
