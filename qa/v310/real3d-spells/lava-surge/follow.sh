#!/usr/bin/env bash
set -euo pipefail
case "$1" in
 normal)
  ONLY='ally-1-7-740-preview' MOVIE=1 node test.cjs old.html film-old
  ONLY='ally-1-7-740-preview' MOVIE=1 NEW=1 node test.cjs new.html film-new
  python compare.py film-old/result.json film-new/result.json
 ;;
 low)
  LOW=1 ONLY='enemy-2-7-800-preview' MOVIE=1 node test.cjs old.html film-old-low
  LOW=1 ONLY='enemy-2-7-800-preview' MOVIE=1 NEW=1 node test.cjs new.html film-new-low
  python compare.py film-old-low/result.json film-new-low/result.json
 ;;
 fallback)
  ONLY='ally-1-7-740-preview' QUICK=1 NOGL=1 NEW=1 node test.cjs new.html fallback
  ONLY='ally-1-7-740-preview' QUICK=1 LOSS=1 NEW=1 node test.cjs new.html loss
  ONLY='ally-1-7-740-mixed' QUICK=1 DENSE=1 node test.cjs old.html fault-base
  ONLY='ally-1-7-740-mixed' QUICK=1 FAIL=1 NEW=1 node test.cjs new.html fault
  python fallback-check.py
 ;;
 prior)
  for b in old new;do
   NEW=1 QUICK=1 ONLY='ally-1-7-740-preview' node "../ash-ring/test.cjs" "$b.html" "ash-$b"
   NEW=1 ONLY='enemy-2-7-800-prior' node "../storm-hammer/test.cjs" "$b.html" "prior-$b"
   NEW=1 SMOKE=1 ONLY='ally-1-7-740-preview' node "../red-tail/test.cjs" "$b.html" "red-$b"
  done
  python prior-check.py
 ;;
esac
