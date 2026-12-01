#!/usr/bin/env bash
set -euo pipefail
app=com.arenaforgepro.game.m01r3qa
mkdir -p native-results
adb install artifacts/ArenaForgePro_M01_R3_QA.apk | tee native-results/install.txt
grep -q Success native-results/install.txt
adb shell wm density 160
for size in 360x800 360x740; do
  adb shell am force-stop "$app"
  adb shell wm size "$size"
  adb logcat -c
  adb shell am start -W -n "$app/com.arenaforgepro.game.GameActivity" | tee "native-results/start-$size.txt"
  grep -q 'Status: ok' "native-results/start-$size.txt"
  ready=0
  for attempt in {1..30}; do
    if adb shell uiautomator dump /sdcard/m01-window.xml >/dev/null &&
      adb pull /sdcard/m01-window.xml "native-results/window-$size.xml" >/dev/null &&
      grep -Eiq 'Misafir|Google ile giriş|Şifremi unuttum|Hesap oluştur' "native-results/window-$size.xml" &&
      ! grep -Eq 'Oyun yükleme durumu|Oyun açılamadı' "native-results/window-$size.xml"; then
      ready=1
      break
    fi
    sleep 1
  done
  adb exec-out screencap -p > "native-results/arena-$size.png"
  adb logcat -d -s AndroidRuntime:F > "native-results/runtime-$size.txt"
  test "$ready" -eq 1
  adb shell pidof "$app"
  adb shell dumpsys meminfo "$app" > "native-results/meminfo-$size.txt"
  adb shell dumpsys gfxinfo "$app" > "native-results/gfxinfo-$size.txt"
  adb shell dumpsys webviewupdate > "native-results/webview-$size.txt"
  if grep -E 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game' "native-results/runtime-$size.txt"; then exit 1; fi
done
