#!/usr/bin/env bash
set -euo pipefail
apk=app/build/outputs/apk/debug/app-debug.apk
pkg=com.arenaforgepro.game.v309test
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
  for attempt in {1..6}; do
    adb shell uiautomator dump /sdcard/arena-c04.xml >/dev/null
    adb pull /sdcard/arena-c04.xml "$results/window-$width.xml"
    if grep -Eqi 'Misafir|Google ile giriş|Şifremi unuttum|Hesap oluştur' "$results/window-$width.xml"; then break; fi
    sleep 4
  done
  adb shell pidof "$pkg" | tee "$results/pid-$width.txt"
  adb exec-out screencap -p > "$results/android-$width.png"
  adb logcat -d -s AndroidRuntime:F > "$results/runtime-$width.txt"
  if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game\.v309test' "$results/runtime-$width.txt"; then exit 1; fi
  grep -Eqi 'Misafir|Google ile giriş|Şifremi unuttum|Hesap oluştur' "$results/window-$width.xml"
done
