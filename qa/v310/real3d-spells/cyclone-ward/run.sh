#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright module path}"
mkdir -p logs-v4
pids=()
for v in old v4; do
 for l in 0 1; do
  r=0; src=old.html; if [[ $v == v4 ]];then r=1;src=new-v4.html;fi
  NEW="$r" LOW="$l" node test.cjs "$src" "$v-$l" >"logs-v4/$v-$l.log" 2>&1 &
  pids+=("$!")
 done
done
i=0; for p in "${pids[@]}";do wait "$p" || i=1;done;exit "$i"
