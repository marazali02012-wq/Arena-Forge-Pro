#!/usr/bin/env bash
set -euo pipefail
apk=${1:?instrumented debug APK}
version="$(awk -F= '$1=="versionCode"{print $2}' version.properties)"
[[ "$version" == 315 ]]
app="com.arenaforgepro.game.v${version}test"
out="${AF_NATIVE_OUT:?absolute isolated output}"
mkdir -p "$out"
adb install -r "$apk" | tee "$out/install.txt"
grep -q Success "$out/install.txt"
adb shell pm path "$app" | tee "$out/installed-package.txt"
grep -q '^package:' "$out/installed-package.txt"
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

 node qa/v315-matched/driver.cjs "$which" "$d" >"$d/driver.log" 2>&1 &
 driver=$!
 for attempt in {1..180}; do
   [[ -s "$d/record-ready" ]] && break
   kill -0 "$driver" 2>/dev/null || break
   sleep 1
 done
 if [[ ! -s "$d/record-ready" ]]; then
   cat "$d/driver.log"; kill "$driver" 2>/dev/null || true; exit 1
 fi

 remote="/data/misc/perfetto-traces/arena-v315-$which.pftrace"
 adb shell rm -f "$remote"
 adb shell dumpsys webviewupdate >"$d/webview.txt"
 adb shell dumpsys gfxinfo "$app" reset >"$d/gfx-reset.txt"
 printf 'host_before_ms=%s\n' "$(date +%s%3N)" > "$d/clock-anchor.txt"
 adb shell 'date +%s%3N; cat /proc/uptime' >> "$d/clock-anchor.txt"
 printf 'host_after_ms=%s\n' "$(date +%s%3N)" >> "$d/clock-anchor.txt"
 adb shell perfetto -o "$remote" -t 52s -b 32mb sched freq idle am wm gfx view dalvik >"$d/perfetto.log" 2>&1 &
 recording=$!
 sleep 2
 kill -0 "$recording"
 touch "$d/record-running"
 wait "$driver" || status=$?
 adb shell dumpsys gfxinfo "$app" framestats >"$d/gfx-framestats.txt"
 adb shell dumpsys SurfaceFlinger --list >"$d/surface-list.txt" || true
 wait "$recording"
 adb pull "$remote" "$d/android.pftrace" >>"$d/perfetto.log" 2>&1
 adb shell rm -f "$remote"
 test -s "$d/android.pftrace"
 adb logcat -d -s AndroidRuntime:F >"$d/runtime.txt" || true
 adb exec-out screencap -p >"$d/last.png" || true
 cat "$d/driver.log"
 if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game' "$d/runtime.txt"; then exit 1; fi
 test "$status" = 0
 test -s "$d/last.png"
done
