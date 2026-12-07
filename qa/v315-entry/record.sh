#!/usr/bin/env bash
set -euo pipefail
apk=${1:?isolated QA APK}
app=com.arenaforgepro.game.v315test
out="$PWD/native-battle-results"
adb install -r "$apk" | tee "$out/install.txt"
grep -q Success "$out/install.txt"
adb shell wm density 160
adb shell wm size 360x740
adb shell svc wifi disable
adb shell svc data disable
trap 'adb forward --remove tcp:9222 >/dev/null 2>&1 || true; adb shell svc wifi enable >/dev/null 2>&1 || true; adb shell svc data enable >/dev/null 2>&1 || true' EXIT
status=0
for route in auto tap; do
 d="$out/$route"
 mkdir -p "$d"
 adb shell am force-stop "$app"
 adb shell pm clear "$app" | tee "$d/reset.txt"
 adb logcat -c
 adb shell am start -W -n "$app/com.arenaforgepro.game.GameActivity" | tee "$d/launch.txt"
 grep -q 'Status: ok' "$d/launch.txt"
 pid="$(adb shell pidof "$app" | tr -d '\r' | awk '{print $1}')"
 [[ "$pid" =~ ^[1-9][0-9]*$ ]]
 adb forward --remove tcp:9222 >/dev/null 2>&1 || true
 adb forward tcp:9222 "localabstract:webview_devtools_remote_$pid"
 node qa/v315-entry/driver.cjs "$route" "$d" > "$d/driver.log" 2>&1 &
 driver=$!
 for step in {1..125}; do
   [[ -s "$d/home-ready" ]] && break
   kill -0 "$driver" 2>/dev/null || break
   sleep 1
 done
 if [[ ! -s "$d/home-ready" ]]; then
   cat "$d/driver.log"; kill "$driver" 2>/dev/null || true; status=1; continue
 fi
 adb exec-out screencap -p > "$d/01-home.png"
 remote="/sdcard/arena-v315-entry-$route.mp4"
 adb shell rm -f "$remote"
 date +%s%3N > "$d/record-request-ms.txt"
 adb shell screenrecord --bit-rate 3000000 --time-limit 9 "$remote" >"$d/record.log" 2>&1 &
 recording=$!
 sleep 1
 if ! kill -0 "$recording"; then cat "$d/record.log"; kill "$driver" 2>/dev/null || true; status=1; continue; fi
 touch "$d/record-running"
 wait "$driver" || status=1
 adb exec-out screencap -p > "$d/02-arena.png"
 wait "$recording" || status=1
 adb pull "$remote" "$d/entry.mp4" || status=1
 adb shell rm -f "$remote"
 adb logcat -d -s AndroidRuntime:F > "$d/runtime.txt"
 if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game' "$d/runtime.txt"; then status=1; fi
 cat "$d/driver.log"
 test -s "$d/entry.json" && test -s "$d/entry.mp4" || status=1
done
exit "$status"
