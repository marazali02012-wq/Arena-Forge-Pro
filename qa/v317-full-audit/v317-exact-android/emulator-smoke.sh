#!/usr/bin/env bash
set -euo pipefail
apk=app/build/outputs/apk/debug/app-debug.apk
pkg=com.arenaforgepro.game.v317test
activity=com.arenaforgepro.game.GameActivity
results=fragment-emulator
mkdir -p "$results"
adb install "$apk"
adb shell svc wifi disable
adb shell svc data disable
adb shell wm density 160
for width in 740 800; do
  adb shell am force-stop "$pkg"
  adb shell wm size "360x$width"
  adb logcat -c
  adb shell am start -W -n "$pkg/$activity" | tee "$results/start-$width.txt"
  grep -Fq 'Status: ok' "$results/start-$width.txt"
  for attempt in {1..12}; do
    adb shell rm -f /sdcard/arena-c04.xml
    adb shell uiautomator dump /sdcard/arena-c04.xml >/dev/null
    adb pull /sdcard/arena-c04.xml "$results/window-$width.xml"
    if grep -Fq 'Oyun açılamadı' "$results/window-$width.xml"; then break; fi
    if python3 qa/v317-full-audit/c04-emulator-result/screen_ready.py "$results/window-$width.xml"; then break; fi
    sleep 3
  done
  adb shell pidof "$pkg" | tee "$results/pid-$width.txt"
  adb exec-out screencap -p > "$results/android-$width.png"
  adb logcat -d -s AndroidRuntime:F > "$results/runtime-$width.txt"
  if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game\.v317test' "$results/runtime-$width.txt"; then exit 1; fi
  if grep -Fq 'Oyun açılamadı' "$results/window-$width.xml"; then exit 1; fi
  python3 qa/v317-full-audit/c04-emulator-result/screen_ready.py "$results/window-$width.xml"
done

