#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright module path}"
only=${ONLY:-}; movie=${MOVIE:-0}
mkdir -p logs
pids=()
for fmt in old new; do
 for low in 0 1; do
  flag=0; [[ $fmt == old ]] || flag=1
  ONLY="$only" MOVIE="$movie" NEW="$flag" LOW="$low" node test.cjs "$fmt.html" "$fmt-$low" >"logs/$fmt-$low.log" 2>&1 &
  pids+=("$!")
 done
done
rc=0
for p in "${pids[@]}"; do wait "$p" || rc=1; done
exit "$rc"
