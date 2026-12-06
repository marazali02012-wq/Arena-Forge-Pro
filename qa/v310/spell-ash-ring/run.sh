#!/bin/sh
# Run beside fixture files with B=Chromium and NODE_PATH=Playwright.
set -eu
cp "$1" old.html
python patch.py old.html new.html
python syntax.py new.html
for low in 0 1; do
 LOW=$low MOVIE=1 node test.cjs old.html "old-$low"
 NEW=1 LOW=$low MOVIE=1 node test.cjs new.html "new-$low"
done
python compare.py >COMPARE.json
python proof.py
sh sanity.sh
