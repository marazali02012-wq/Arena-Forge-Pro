#!/usr/bin/env bash
set -euo pipefail
apk=${1:?isolated QA APK}
app=com.arenaforgepro.game.v315test
out="$PWD/native-battle-results"
adb install -r "$apk" | tee "$out/install.txt"
grep -q Success "$out/install.txt"
adb shell wm density 160
adb shell svc wifi disable
adb shell svc data disable
trap 'adb forward --remove tcp:9222 >/dev/null 2>&1 || true; adb shell svc wifi enable >/dev/null 2>&1 || true; adb shell svc data enable >/dev/null 2>&1 || true' EXIT
adb shell dumpsys webviewupdate > "$out/webview.txt"
for width in 740 800; do
  d="$out/$width"
  mkdir -p "$d"
  adb shell wm size "360x$width"
  adb shell am force-stop "$app"
  adb shell pm clear "$app"
  adb logcat -c
  adb shell am start -W -n "$app/com.arenaforgepro.game.GameActivity" | tee "$d/launch.txt"
  grep -q 'Status: ok' "$d/launch.txt"
  pid="$(adb shell pidof "$app" | tr -d '\r' | awk '{print $1}')"
  [[ "$pid" =~ ^[1-9][0-9]*$ ]]
  adb forward --remove tcp:9222 >/dev/null 2>&1 || true
  adb forward tcp:9222 "localabstract:webview_devtools_remote_$pid"
  node qa/v315-grave-hit/android.cjs "$d" | tee "$d/driver.log"
  adb logcat -d -s AndroidRuntime:F > "$d/runtime.txt"
  ! grep -Eq 'FATAL EXCEPTION' "$d/runtime.txt"
done
