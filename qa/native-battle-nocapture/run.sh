#!/usr/bin/env bash
set -euo pipefail
apk=${1:?instrumented debug APK}
app=com.arenaforgepro.game.v313test
out="$PWD/native-battle-results"
mkdir -p "$out"
adb install "$apk" | tee "$out/install.txt"
grep -q Success "$out/install.txt"
adb shell wm density 160
adb shell svc wifi disable
adb shell svc data disable
clean(){
 adb forward --remove tcp:9222 >/dev/null 2>&1 || true
 adb shell svc wifi enable >/dev/null 2>&1 || true
 adb shell svc data enable >/dev/null 2>&1 || true
}
trap clean EXIT
which=${AF_NATIVE_PROFILE:?normal, low, or classic-low}
case "$which" in normal|low|classic-low) ;; *) exit 2;; esac
for k in 1; do
 d="$out/$which"; mkdir -p "$d"
 adb shell am force-stop "$app"
 adb shell pm clear "$app" | tee "$d/storage-reset.txt"
 adb shell wm size 360x740
 adb logcat -c
 adb shell am start -W -n "$app/com.arenaforgepro.game.GameActivity" | tee "$d/launch.txt"
 grep -q 'Status: ok' "$d/launch.txt"
 pid="$(adb shell pidof "$app" | tr -d '\r' | awk '{print $1}')"
 [[ "$pid" =~ ^[1-9][0-9]*$ ]]
 adb forward --remove tcp:9222 >/dev/null 2>&1 || true
 adb forward tcp:9222 "localabstract:webview_devtools_remote_$pid"
 status=0
 node qa/native-battle-nocapture/driver.cjs "$which" "$d" >"$d/driver.log" 2>&1 || status=$?
 adb logcat -d -s AndroidRuntime:F >"$d/runtime.txt" || true
 adb exec-out screencap -p >"$d/last.png" || true
 cat "$d/driver.log"
 if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game' "$d/runtime.txt"; then exit 1; fi
 test "$status" = 0
 test -s "$d/last.png"
done
