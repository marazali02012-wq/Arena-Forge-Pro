#!/usr/bin/env bash
set -Eeuo pipefail
width="$1"
[[ "$width" == 740 || "$width" == 800 ]]
pkg=com.arenaforgepro.game.v317test
activity=com.arenaforgepro.game.GameActivity
apk=app/build/outputs/apk/debug/app-debug.apk
results=fragment-emulator
helper=qa/v317-full-audit/v317-exact-android/ui-point.py
mkdir -p "$results"
trap 'rc=$?; timeout 20 adb exec-out screencap -p >"$results/final.png" || true; timeout 20 adb logcat -d -s AndroidRuntime:E ActivityTaskManager:I chromium:I >"$results/final-logcat.txt" || true; exit "$rc"' EXIT
a(){ timeout 45 adb "$@"; }
shot(){ a exec-out screencap -p >"$results/$1.png"; }
ui(){
 local target="$1" remote=/sdcard/arena-v317-current.xml
 rm -f -- "$target"
 a shell rm -f "$remote" || return 1
 a shell uiautomator dump "$remote" >/dev/null || return 1
 a shell test -s "$remote" || return 1
 local tmp="${target}.partial"
 if ! a exec-out cat "$remote" >"$tmp" || ! python3 -c 'import sys, xml.etree.ElementTree as E; assert E.parse(sys.argv[1]).getroot().tag=="hierarchy"' "$tmp" 2>/dev/null; then
   rm -f -- "$tmp"
   return 1
 fi
 mv -- "$tmp" "$target"
}
a install "$apk" | tee "$results/install.txt"
grep -Fxq Success "$results/install.txt"
a shell pm path "$pkg" | tee "$results/package.txt"
a shell cmd connectivity airplane-mode enable
a shell svc wifi disable
a shell settings get global airplane_mode_on | tee "$results/airplane.txt"
a shell settings get global wifi_on | tee "$results/wifi.txt"
a shell dumpsys connectivity >"$results/connectivity.txt"
grep -Fxq 1 "$results/airplane.txt"
grep -Fxq 0 "$results/wifi.txt"
grep -Eq 'Active default network: (none|null)' "$results/connectivity.txt"
a shell dumpsys webviewupdate >"$results/webview.txt"
a shell wm density 160
a shell wm size "360x$width"
a shell input keyevent 82
a logcat -c
a shell am start -n "$pkg/$activity" | tee "$results/start.txt"
pos=""
for n in {1..16}; do
 if ui "$results/login.xml" && pos="$(python3 "$helper" "$results/login.xml" guest)"; then break; fi
 shot "wait-$n" || true
 sleep 2
done
test -n "$pos"
shot login
read -r x y <<<"$pos"
a shell input tap "$x" "$y"
phase=unknown
gift_tapped=0
probe=qa/v317-full-audit/android-current-kvm/onboarding.py
for n in {1..30}; do
 if ui "$results/guest.xml"; then
  if ! state="$(python3 "$probe" "$results/guest.xml")"; then sleep 2; continue; fi
  if [[ "$state" == gift\ * && "$gift_tapped" == 0 ]]; then
   shot gift
   cp "$results/guest.xml" "$results/gift.xml"
   read -r _ x y <<<"$state"
   a shell input tap "$x" "$y"
   gift_tapped=1
  elif [[ "$gift_tapped" == 1 && "$state" == training ]]; then
   phase=training
   break
  elif [[ "$gift_tapped" == 0 ]] && pos="$(python3 "$helper" "$results/guest.xml" skip)"; then
   shot story
   read -r x y <<<"$pos"; a shell input tap "$x" "$y"
  fi
 fi
 sleep 2
done
shot guest
printf '%s\n' "$phase" | tee "$results/guest-state.txt"
[[ "$phase" == training && "$gift_tapped" == 1 ]]
a logcat -d -s AndroidRuntime:F >"$results/runtime.txt"
! grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game\.v317test' "$results/runtime.txt"
