#!/usr/bin/env bash
set -euo pipefail
: "${FIXTURES:?Previously verified fixtures}" "${PROOFS:?Persistent paired results}" "${B:?Chromium}" "${NODE_PATH:?Playwright}"
export NEW=1
for f in "$@";do
 [[ ! -s "$PROOFS/$f.pass" ]] || continue
 extra=(); fix="$FIXTURES/$f-test.cjs"; layout=0
 case "$f" in
  eternal-frost|root-quake) key=ally-1-1-740-preview; layout=1;;
  winter-wall|ice-fracture|frost-needles|frost-wind) key=ally-1-4-740-preview; layout=1;;
  root-pull|root-bond|branching-lightning|verdant-heal|cyclone-ward) key=ally-1-4-740-preview; extra=(QUICK=1);;
  sky-armor) key=ally-1-1-740-preview; extra=(QUICK=1);;
  sky-cleave) key=ally-1-7-740-preview; extra=(QUICK=1);;
  soul-ash) key=ally-1-7-740-mixed; extra=(QUICK=1);;
  lava-surge) key=ally-1-7-740-mixed;;
  ash-ring) key=ally-1-7-740-meteor;;
  red-tail) key=ally-1-7-740-preview; extra=(SMOKE=1);;
  storm-hammer) key=enemy-2-7-800-prior;;
  wind-guard) key=ally-1-7-740-preview; extra=(QUICK=1);;
  ember-oath) key=ally-1-4-740-dual; extra=(SMOKE=1);;
  shadow-obelisk|shadow-might|night-wing|dusk-horn) key=ally-1-4-740-preview; layout=1;;
  *) exit 42;;
 esac
 if [[ $layout == 1 ]];then fix="$FIXTURES/$f-layout.cjs"; fi
 for j in old new;do
  dir="reg-$f-$j"; gz="$PROOFS/$dir.json.gz"; log="$PROOFS/$dir.log"; mkdir -p "$dir"
  if [[ ! -s "$gz" ]];then
   env ONLY="$key" "${extra[@]}" node "$fix" "$j.html" "$dir" >"$log" 2>&1
   gzip -c "$dir/result.json" >"$gz.tmp"; mv "$gz.tmp" "$gz"
  else gzip -dc "$gz" >"$dir/result.json";fi
 done
 if [[ $layout == 0 ]];then
  cmp "reg-$f-old/result.json" "reg-$f-new/result.json"
  printf 'EXACT %s %s\n' "$f" "$key" >"$PROOFS/$f.pass"
 else
  # Old helpers use the test name for logging, so spell identity is appended explicitly.
  python reg-native-layout.py "reg-$f-old/result.json" "reg-$f-new/result.json" >"$PROOFS/layout-$f.log"
  printf 'EXACT %s %s (native-lane-relative)\n' "$f" "$key" >"$PROOFS/$f.pass"
 fi
done
