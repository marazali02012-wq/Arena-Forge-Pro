#!/usr/bin/env bash
set -euo pipefail
width="${1:?width}"
base=qa/v317-full-audit/b07-current-android
# Initial accepted tutorial and force-stop/reentry leave the cold post-onboarding home ready.
bash qa/v317-full-audit/android-tutorial-clock/replay.sh "$width"
out=fragment-emulator/ten-match
mkdir -p "$out"
pid="$(adb shell pidof com.arenaforgepro.game.v317test | tr -d '\r')"
[[ "$pid" =~ ^[0-9]+$ ]]
port="$(adb forward tcp:0 "localabstract:webview_devtools_remote_$pid")"
[[ "$port" =~ ^[0-9]+$ ]]
trap 'adb forward --remove "tcp:$port" >/dev/null || true' EXIT
node "$base/repeat.mjs" "$port" "$out" "$width" "$pid"
python3 "$base/analyze.py" "$out" | tee "$out/SERIES.json"
