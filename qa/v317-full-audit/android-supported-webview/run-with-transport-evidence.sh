#!/usr/bin/env bash
set -euo pipefail
out=upgrade-evidence
mkdir -p "$out"
# Record the transport separately from the game acceptance log.
monitor() {
  while :; do
    {
      date -u '+%FT%TZ'
      timeout 3 adb devices -l || :
      pgrep -l -f 'qemu-system-x86_64' || :
    } >> "$out/transport-timeline.txt" 2>&1
    sleep 5
  done
}
monitor &
watcher=$!
finish() {
  local rc=$?
  trap - EXIT
  kill "$watcher" 2>/dev/null || :
  wait "$watcher" 2>/dev/null || :
  printf '%s\n' "$rc" > "$out/upgrade-exit.txt"
  if (( rc != 0 )); then
    timeout 5 adb get-state > "$out/final-adb-state.txt" 2>&1 || :
    timeout 8 adb logcat -d -t 200 -b crash > "$out/android-crash.txt" 2>&1 || :
    ps -eo pid,comm | grep -Ei 'adb|qemu|emulator' > "$out/final-host-processes.txt" || :
  fi
  exit "$rc"
}
trap finish EXIT
bash qa/v317-full-audit/android-supported-webview/webview-precheck.sh
bash qa/v317-full-audit/android-visible-gate/verify.sh 800 2>&1 | tee "$out/result.log"
