#!/usr/bin/env bash
set -euo pipefail
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright path}"
echo '31b532f96adb63aeeeb3541d059f50d03f76aef7dfc5aa30a481bde90dc82a52  old.html'|sha256sum -c
python patch.py old.html new.html
echo 'c926ed8271af9a584c03ac9d4736d53217ba6f19c1cfe86bd049b2b1a4cf18a8  new.html'|sha256sum -c
python patch.py new.html undone.html --reverse
cmp old.html undone.html
python syntax.py new.html
node --check ash3d.js
node mesh-check.cjs
node --check test.cjs
node test.cjs old.html base > base.log
NEW=1 node test.cjs new.html cand > cand.log
LOW=1 node test.cjs old.html base-low > base-low.log
LOW=1 NEW=1 node test.cjs new.html cand-low > cand-low.log
python compare.py base/result.json cand/result.json
python compare.py base-low/result.json cand-low/result.json
for a in normal low fallback prior; do bash follow.sh "$a"; done
python proof.py
