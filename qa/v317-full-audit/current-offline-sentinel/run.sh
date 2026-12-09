#!/usr/bin/env bash
set -euo pipefail
mode="${1:?mode}"; width="${2:?width}"; src="${3:?source}"; out="${4:?out}"
[[ "$mode" == arena || "$mode" == flag ]]
[[ "$width" == 740 || "$width" == 800 ]]
mkdir -p "$out"
printf '591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b  %s\n' "$src" | sha256sum -c -
# Temporary QA watchdog only: enough 1x time for the full timer and overtime.
orig="qa/v317-full-audit/b04-local-reopen-matrix/$mode-reload.py"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
test "$(grep -Fc 'for i in range(180):' "$orig")" -eq 1
sed 's/for i in range(180):/for i in range(440):/' "$orig" > "$tmp/run.py"
python3 -u "$tmp/run.py" "$src" "$out" win "$width" 2>&1 | tee "$out/match.log"
