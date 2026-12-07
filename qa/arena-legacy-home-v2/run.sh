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
 if [[ "$which" == low ]]; then adb shell wm size 360x800; else adb shell wm size 360x740; fi
 adb shell dumpsys webviewupdate >"$d/webview.txt"
 adb logcat -c
 adb shell am start -W -n "$app/com.arenaforgepro.game.GameActivity" | tee "$d/launch.txt"
 grep -q 'Status: ok' "$d/launch.txt"
 pid="$(adb shell pidof "$app" | tr -d '\r' | awk '{print $1}')"
 [[ "$pid" =~ ^[1-9][0-9]*$ ]]
 adb forward --remove tcp:9222 >/dev/null 2>&1 || true
 adb forward tcp:9222 "localabstract:webview_devtools_remote_$pid"
 status=0

 node qa/arena-legacy-home-v2/driver.cjs "$which" "$d" >"$d/driver.log" 2>&1 &
 driver=$!
 for attempt in {1..180}; do
   [[ -s "$d/record-ready" ]] && break
   kill -0 "$driver" 2>/dev/null || break
   sleep 1
 done
 if [[ ! -s "$d/record-ready" ]]; then
   cat "$d/driver.log"; kill "$driver" 2>/dev/null || true; exit 1
 fi
 remote="/sdcard/arena-transition-$which.mp4"
 adb shell rm -f "$remote"
 date +%s%3N >"$d/record-launch-epoch-ms.txt"
 adb shell screenrecord --bit-rate 2400000 --time-limit 65 "$remote" >"$d/record.log" 2>&1 &
 recording=$!
 touch "$d/record-running"
 wait "$driver" || status=$?
 sleep 1
 adb shell pkill -INT -x screenrecord >/dev/null 2>&1 || true
 wait "$recording" || true
 adb pull "$remote" "$d/clip.mp4" >>"$d/record.log" 2>&1
 adb shell rm -f "$remote"
 test -s "$d/clip.mp4"
 adb logcat -d -s AndroidRuntime:F >"$d/runtime.txt" || true
 adb exec-out screencap -p >"$d/last.png" || true
 cat "$d/driver.log"
 if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game' "$d/runtime.txt"; then exit 1; fi
 test "$status" = 0
 test -s "$d/last.png"
done
