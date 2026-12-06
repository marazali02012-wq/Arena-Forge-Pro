#!/usr/bin/env bash
set -euo pipefail
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright path}"
echo 'c926ed8271af9a584c03ac9d4736d53217ba6f19c1cfe86bd049b2b1a4cf18a8  old.html' | sha256sum -c
python patch.py old.html new.html
echo 'b7148c67c1ceae7e97bdec34d16583cafec0fe37e713ff0b9001f8364b643d2b  new.html' | sha256sum -c
python patch.py new.html undone.html --reverse
cmp old.html undone.html
node mesh-check.cjs
python syntax.py new.html
node --check test.cjs
node test.cjs old.html base
NEW=1 node test.cjs new.html cand
LOW=1 node test.cjs old.html base-low
LOW=1 NEW=1 node test.cjs new.html cand-low
python compare.py base/result.json cand/result.json
python compare.py base-low/result.json cand-low/result.json
for k in normal low fallback prior;do bash follow.sh "$k";done
python proof.py
