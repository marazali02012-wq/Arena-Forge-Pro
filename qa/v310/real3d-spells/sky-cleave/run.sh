#!/usr/bin/env bash
set -euo pipefail
: "${B:?Chromium yolu}" "${NODE_PATH:?Playwright yolu}"
old=${1:?Yedi büyülü önceki exact HTML}
sha256sum --check <(printf '%s  %s\n' ac8999545d970ea8251dc8e4083d9fb5c121b4f958386bd2b548f01900abe80c "$old")
python3 chain-patch.py "$old" candidate.html
sha256sum --check <(printf '%s  %s\n' a4985db33092debbde92a8157953b247d39ec4fc2c93da6d1225f92f899e203b candidate.html)
python3 chain-patch.py candidate.html reverse.html --reverse;cmp "$old" reverse.html
python3 syntax.py candidate.html;node mesh-check.cjs
MOVIE=1 node test.cjs "$old" base-normal & a=$!
MOVIE=1 LOW=1 node test.cjs "$old" base-low & b=$!
MOVIE=1 NEW=1 node test.cjs candidate.html final-normal & c=$!
MOVIE=1 LOW=1 NEW=1 node test.cjs candidate.html final-low & d=$!
wait "$a";wait "$b";wait "$c";wait "$d"
{ python3 compare.py base-normal final-normal;python3 compare.py base-low final-low; } >COMPARE.jsonl
python3 proof.py
