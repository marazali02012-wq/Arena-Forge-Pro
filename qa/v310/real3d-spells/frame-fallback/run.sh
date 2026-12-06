#!/usr/bin/env bash
set -euo pipefail
old="$(realpath "${1:?previous four-spell HTML}")"
: "${B:?Chromium headless executable}" "${NODE_PATH:?Playwright modules}"
cd "$(dirname "$0")"
echo "04ad52080b870cb7ae7320c77c3f222fbcd6027a42d4be93964e7110dd9ce7cb  $old" | sha256sum -c
python frame-patch.py "$old" fixed.html
echo "31b532f96adb63aeeeb3541d059f50d03f76aef7dfc5aa30a481bde90dc82a52  fixed.html" | sha256sum -c
python frame-patch.py fixed.html undone.html --reverse
cmp "$old" undone.html
python syntax.py fixed.html
python make-mixed.py
node --check in-frame.cjs; node --check mixed.cjs
node in-frame.cjs "$old" normal-old
node in-frame.cjs fixed.html normal-new
INJECT=throw node in-frame.cjs "$old" qa-old
FIX=1 INJECT=throw node in-frame.cjs fixed.html qa-new
for kind in context copy; do
 INJECT="$kind" node in-frame.cjs "$old" "$kind-old"
 FIX=1 INJECT="$kind" node in-frame.cjs fixed.html "$kind-new"
done
LOW=1 node in-frame.cjs "$old" low-normal-old
LOW=1 node in-frame.cjs fixed.html low-normal-new
LOW=1 INJECT=throw node in-frame.cjs "$old" low-throw-old
LOW=1 FIX=1 INJECT=throw node in-frame.cjs fixed.html low-throw-new
MIX=ember AT=2 INJECT=throw node mixed.cjs "$old" ember-old
MIX=ember AT=2 FIX=1 INJECT=throw node mixed.cjs fixed.html ember-new
MIX=hammer INJECT=copy node mixed.cjs "$old" hammer-old
MIX=hammer FIX=1 INJECT=copy node mixed.cjs fixed.html hammer-new
python parity.py normal-old normal-new qa-old qa-new context-old context-new copy-old copy-new
python parity.py low-normal-old low-normal-new low-throw-old low-throw-new
python parity.py ember-old ember-new
python parity.py hammer-old hammer-new
python screen.py
