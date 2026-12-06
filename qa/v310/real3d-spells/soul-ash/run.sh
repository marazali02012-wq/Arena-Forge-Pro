#!/usr/bin/env bash
set -euo pipefail
# Run from this folder; B points at Chromium, NODE_PATH at Playwright.
: "${B:?Chromium yolu}" "${NODE_PATH:?Playwright yolu}"
old=${1:?Previous exact 6-spell HTML}
sha256sum --check <(printf '%s  %s\n' b7148c67c1ceae7e97bdec34d16583cafec0fe37e713ff0b9001f8364b643d2b "$old")
python3 soul-patch.py "$old" candidate.html
sha256sum --check <(printf '%s  %s\n' ac8999545d970ea8251dc8e4083d9fb5c121b4f958386bd2b548f01900abe80c candidate.html)
python3 soul-patch.py candidate.html reverse.html --reverse
cmp "$old" reverse.html
python3 syntax.py candidate.html
node mesh-check.cjs
# At most four isolated browsers.
MOVIE=1 node test.cjs "$old" fin-old & a=$!
MOVIE=1 LOW=1 node test.cjs "$old" fin-old-low & b=$!
MOVIE=1 NEW=1 node test.cjs candidate.html v3-new & c=$!
MOVIE=1 NEW=1 LOW=1 node test.cjs candidate.html v3-new-low & d=$!
wait "$a"; wait "$b"; wait "$c"; wait "$d"
{ python3 compare.py fin-old v3-new; python3 compare.py fin-old-low v3-new-low; } >COMPARE.jsonl
python3 proof-soul.py
