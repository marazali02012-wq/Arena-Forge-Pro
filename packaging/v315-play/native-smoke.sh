#!/usr/bin/env bash
set -euo pipefail
apk=${1:?}
app=com.arenaforgepro.game
mkdir -p native-results
adb install "$apk" | tee native-results/install.txt
grep -q 'Success' native-results/install.txt
adb shell wm density 160
adb shell svc wifi disable
adb shell svc data disable
trap 'adb shell svc wifi enable || true; adb shell svc data enable || true' EXIT
for size in 360x740 360x800; do
  adb shell am force-stop "$app"
  adb shell pm clear "$app"
  adb shell wm size "$size"
  adb logcat -c
  adb shell am start -W -n "$app/com.arenaforgepro.game.GameActivity" | tee "native-results/start-$size.txt"
  grep -q 'Status: ok' "native-results/start-$size.txt"
  ready=0
  for attempt in {1..25}; do
    if adb shell uiautomator dump /sdcard/v315-window.xml >/dev/null &&
       adb pull /sdcard/v315-window.xml "native-results/window-$size.xml" >/dev/null &&
       grep -Eiq 'Misafir|Google ile giriş|Şifremi unuttum|Hesap oluştur' "native-results/window-$size.xml" &&
       ! grep -Eq 'Oyun yükleme durumu|Oyun açılamadı' "native-results/window-$size.xml"; then ready=1; break; fi
    sleep 1
  done
  adb exec-out screencap -p > "native-results/arena-$size.png"
  adb logcat -d -s AndroidRuntime:F > "native-results/runtime-$size.txt"
  test "$ready" = 1
  adb shell pidof "$app"
  pos="$(python3 ${BASH_SOURCE[0]%/*}/ui-point.py "native-results/window-$size.xml" guest)"
  adb shell input tap $pos
  landed=0
  for step in {1..22}; do
    adb shell uiautomator dump /sdcard/v315-home.xml >/dev/null || { sleep 1; continue; }
    adb pull /sdcard/v315-home.xml "native-results/home-$size.xml" >/dev/null || continue
    if python3 ${BASH_SOURCE[0]%/*}/ui-point.py "native-results/home-$size.xml" home >/dev/null; then landed=1; break; fi
    if pos="$(python3 ${BASH_SOURCE[0]%/*}/ui-point.py "native-results/home-$size.xml" skip)"; then adb shell input tap $pos; fi
    sleep 1
  done
  adb exec-out screencap -p >"native-results/home-$size.png"
  adb logcat -d -s AndroidRuntime:F >"native-results/runtime-$size.txt"
  test "$landed" = 1
  if grep -E 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game' "native-results/runtime-$size.txt"; then exit 1; fi
done
