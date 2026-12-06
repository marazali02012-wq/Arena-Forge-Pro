#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright module path}"
mkdir -p logs
pids=()
for v in old v3;do
 for l in 0 1;do
  r=0; src=old.html; if [[ $v != old ]];then r=1;src=new-v3.html;fi
  NEW="$r" LOW="$l" node test.cjs "$src" "$v-$l" >"logs/$v-$l.log" 2>&1 &
  pids+=("$!")
 done
done
r=0;for p in "${pids[@]}";do wait "$p" || r=1;done; exit "$r"
