#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright module path}"
mkdir -p logs
for m in 0 1;do
 LOW="$m" node test-v2.cjs old.html "old-$m" >"logs/old-$m.log" 2>&1
 LOW="$m" NEW=1 node test-v2.cjs new-v2.html "v2-$m" >"logs/v2-$m.log" 2>&1
done
