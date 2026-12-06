#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${B:?Chromium executable}" "${NODE_PATH:?Playwright module path}"
mkdir -p logs
if [[ $# -eq 0 ]];then set -- old new;fi
for v in "$@";do
 for l in 0 1;do
  n=0; [[ $v != new ]] || n=1
  NEW="$n" LOW="$l" node test.cjs "$(if [[ $v == new ]];then echo candidate.html;else echo old.html;fi)" "$v-$l" >"logs/$v-$l.log" 2>&1
 done
done
