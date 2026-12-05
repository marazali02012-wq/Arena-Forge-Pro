#!/usr/bin/env bash
set -euo pipefail
old=$1
new=$2
# Set B to the actual headless Chromium binary and NODE_PATH to Playwright.
while read -r use path; do
 node test.cjs "$path" "/tmp/m18-$use-full"
 LITE=1 node test.cjs "$path" "/tmp/m18-$use-lite"
 CANCEL=stun node test.cjs "$path" "/tmp/m18-$use-stun"
 CANCEL=normal RECORD=1 node test.cjs "$path" "/tmp/m18-$use-normal"
done < <(printf 'base %s\nfinal %s\n' "$old" "$new")
python compare.py
