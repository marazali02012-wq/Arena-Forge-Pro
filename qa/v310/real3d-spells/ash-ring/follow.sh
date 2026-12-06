#!/usr/bin/env bash
set -euo pipefail
mode="$1"
case "$mode" in
 normal)
  MOVIE=1 ONLY='ally-1-7-740-preview' node test.cjs old.html film-old
  MOVIE=1 ONLY='ally-1-7-740-preview' NEW=1 node test.cjs new.html film-new
  python compare.py film-old/result.json film-new/result.json
 ;;
 low)
  LOW=1 MOVIE=1 ONLY='enemy-2-7-800-preview' node test.cjs old.html film-old-low
  LOW=1 MOVIE=1 ONLY='enemy-2-7-800-preview' NEW=1 node test.cjs new.html film-new-low
  python compare.py film-old-low/result.json film-new-low/result.json
 ;;
 fallback)
  ONLY='ally-1-7-740-preview' QUICK=1 NOGL=1 NEW=1 node test.cjs new.html fallback
  ONLY='ally-1-7-740-preview' QUICK=1 LOSS=1 NEW=1 node test.cjs new.html loss
  ONLY='ally-1-7-740-meteor' QUICK=1 DENSE=1 node test.cjs old.html fault-base
  ONLY='ally-1-7-740-meteor' QUICK=1 FAIL=1 NEW=1 node test.cjs new.html fault
  python fallback-compare.py
 ;;
 prior)
  for side in old new; do
   ONLY=enemy-2-7-800-prior NEW=1 node "../storm-hammer/test.cjs" "$side.html" "prior-$side"
   ONLY=ally-1-7-740-preview NEW=1 SMOKE=1 node "../red-tail/test.cjs" "$side.html" "meteor-$side"
  done
  python prior-compare.py
 ;;
esac
