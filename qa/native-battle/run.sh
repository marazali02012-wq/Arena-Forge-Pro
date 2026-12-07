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
for which in normal low classic-low; do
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
 remote="/sdcard/arena-qa-$which.mp4"
 # One recording around guest, battle launch, and live combat. Do not ship the test APK.
 adb shell rm -f "$remote"
 adb shell screenrecord --bit-rate 2000000 --time-limit 47 "$remote" >"$d/screenrecord.txt" 2>&1 &
 rec=$!
 status=0
 node qa/native-battle/driver.cjs "$which" "$d" >"$d/driver.log" 2>&1 || status=$?
 adb exec-out screencap -p >"$d/last.png" || true
 adb logcat -d -s AndroidRuntime:F >"$d/runtime.txt" || true
 adb shell pkill -INT -x screenrecord >/dev/null 2>&1 || true
 wait "$rec" || true
 if adb pull "$remote" "$d/clip.mp4" >>"$d/screenrecord.txt" 2>&1; then
   ffprobe -v error -show_entries format=duration -of json "$d/clip.mp4" >"$d/video-duration.json" || true
   ffmpeg -hide_banner -i "$d/clip.mp4" -vf 'blackdetect=d=0.20:pix_th=0.10:pic_th=0.98' -an -f null - >"$d/video-scan.log" 2>&1 || true
 fi
 adb shell rm -f "$remote" || true
 cat "$d/driver.log"
 if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game' "$d/runtime.txt"; then exit 1; fi
 test "$status" = 0
 test -s "$d/clip.mp4"
done
