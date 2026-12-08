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
  adb shell pm clear "$pkg" | grep -Fq Success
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
  python3 qa/v317-full-audit/v317-exact-android/ui-point.py "$results/window-$width.xml" guest > "$results/guest-tap-$width.txt"
  read -r x y < "$results/guest-tap-$width.txt"
  adb shell input tap "$x" "$y"
  helper=qa/v317-full-audit/v317-exact-android/ui-point.py
  capture_ui() {
    adb shell rm -f /sdcard/arena-v317-guest.xml
    adb shell uiautomator dump /sdcard/arena-v317-guest.xml >/dev/null
    adb pull /sdcard/arena-v317-guest.xml "$1" >/dev/null
  }
  for step in {1..15}; do
    capture_ui "$results/guest-$width.xml"
    if python3 "$helper" "$results/guest-$width.xml" home; then break; fi
    if pos="$(python3 "$helper" "$results/guest-$width.xml" skip)"; then
      if [[ ! -s "$results/tutorial-$width.png" ]]; then
        cp "$results/guest-$width.xml" "$results/tutorial-$width.xml"
        adb exec-out screencap -p > "$results/tutorial-$width.png"
      fi
      read -r x y <<< "$pos"
      adb shell input tap "$x" "$y"
    fi
    sleep 2
  done
  adb exec-out screencap -p > "$results/home-$width.png"
  python3 "$helper" "$results/guest-$width.xml" home
  adb shell am force-stop "$pkg"
  adb shell am start -W -n "$pkg/$activity" | tee "$results/restart-$width.txt"
  grep -Fq 'Status: ok' "$results/restart-$width.txt"
  for step in {1..15}; do
    capture_ui "$results/reopen-$width.xml"
    if python3 "$helper" "$results/reopen-$width.xml" home; then
      printf 'home\n' > "$results/reopen-state-$width.txt"
      break
    fi
    if python3 qa/v317-full-audit/c04-emulator-result/screen_ready.py "$results/reopen-$width.xml" &&
       ! grep -Fq 'Oyun açılamadı' "$results/reopen-$width.xml"; then
      printf 'login\n' > "$results/reopen-state-$width.txt"
      break
    fi
    sleep 2
  done
  adb exec-out screencap -p > "$results/reopen-$width.png"
  test -s "$results/reopen-state-$width.txt"
  adb logcat -d -s AndroidRuntime:F > "$results/guest-runtime-$width.txt"
  if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game\.v317test' "$results/guest-runtime-$width.txt"; then exit 1; fi
done


