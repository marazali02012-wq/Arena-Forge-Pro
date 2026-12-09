#!/usr/bin/env bash
set -euo pipefail
apk=app/build/outputs/apk/debug/app-debug.apk
pkg=com.arenaforgepro.game.v317test
activity=com.arenaforgepro.game.GameActivity
results=fragment-emulator
variant=exact
width="${1:?740 or 800 required}"
[[ "$width" == 740 || "$width" == 800 ]]
mkdir -p "$results"
capture_ui() {
  local target="$1" remote=/sdcard/arena-v317-guest.xml
  rm -f -- "$target"
  adb shell rm -f "$remote" || return 1
  adb shell uiautomator dump "$remote" >/dev/null || return 1
  adb shell test -s "$remote" || return 1
  adb pull "$remote" "$target" >/dev/null 2>&1 || { rm -f -- "$target"; return 1; }
  python3 -c 'import sys, xml.etree.ElementTree as E; assert E.parse(sys.argv[1]).getroot().tag=="hierarchy"' "$target" 2>/dev/null || { rm -f -- "$target"; return 1; }
}
probe_profile() {
  local pid port status=0
  pid="$(adb shell pidof "$pkg" | tr -d '\r')"
  [[ "$pid" =~ ^[0-9]+$ ]] || return 1
  port="$(adb forward tcp:0 "localabstract:webview_devtools_remote_$pid")" || return 1
  [[ "$port" =~ ^[0-9]+$ ]] || return 1
  node qa/v317-full-audit/v317-exact-android/guest-profile.mjs "$port" "$1" || status=$?
  adb forward --remove "tcp:$port"
  return "$status"
}
adb install "$apk"
adb shell cmd connectivity airplane-mode enable
adb shell svc wifi disable
adb shell settings get global airplane_mode_on > "$results/airplane.txt"
adb shell settings get global wifi_on > "$results/wifi.txt"
grep -Fxq 1 "$results/airplane.txt"
grep -Fxq 0 "$results/wifi.txt"
wait_offline() {
  local attempt
  for ((attempt=1;attempt<=${1:-20};attempt++)); do
    timeout 12 adb shell dumpsys connectivity > "$results/connectivity.txt" || true
    if grep -Eq '^Active default network: (none|null)[[:space:]]*$' "$results/connectivity.txt"; then
      printf 'offline confirmed on attempt %s\n' "$attempt" | tee "$results/offline.txt"
      return 0
    fi
    grep -m1 '^Active default network:' "$results/connectivity.txt" >> "$results/network-transition.txt" || true
    sleep 1
  done
  echo 'Offline state not confirmed; did not launch app' >&2
  return 1
}
wait_offline
adb shell wm density 160
adb shell dumpsys webviewupdate > "$results/webview-provider.txt"
for width in "$width"; do
  adb shell am force-stop "$pkg"
  adb shell pm clear "$pkg" | grep -Fq Success
  adb shell wm size "360x$width"
  adb logcat -c
  adb shell am start -W -n "$pkg/$activity" | tee "$results/start-$width.txt"
  grep -Fq 'Status: ok' "$results/start-$width.txt"
  for attempt in {1..12}; do
    if ! capture_ui "$results/window-$width.xml"; then
      printf 'UI snapshot unavailable: entry %s attempt %s\n' "$width" "$attempt" >> "$results/ui-retries.txt"
      sleep 2
      continue
    fi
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
  pid="$(adb shell pidof "$pkg" | tr -d '\r')"
  [[ "$pid" =~ ^[0-9]+$ ]]
  port="$(adb forward tcp:0 "localabstract:webview_devtools_remote_$pid")"
  [[ "$port" =~ ^[0-9]+$ ]]
  training_status=0
  node qa/v317-full-audit/android-card-art/train-card-art.mjs "$port" "$results" "$width" "$variant" || training_status=$?
  adb forward --remove "tcp:$port"
  if ((training_status)); then
    adb exec-out screencap -p > "$results/training-error-$width.png"
    adb logcat -d -s AndroidRuntime WebViewFactory chromium > "$results/training-error-$width.txt"
    exit "$training_status"
  fi
  verdict="$(node -p 'JSON.parse(require("fs").readFileSync(process.argv[1])).outcome' "$results/training-$width.json")"
  [[ "$verdict" == natural-win ]]
  probe_profile "$results/guest-before-$width.json"
  node -e 'const a=require("node:fs");const t=JSON.parse(a.readFileSync(process.argv[1]));const p=JSON.parse(a.readFileSync(process.argv[2]));for(const k of ["credits","xp","wins","battles"])if(t.after[k]!==p[k])throw Error("earned field not saved: "+k)' "$results/training-$width.json" "$results/guest-before-$width.json"
  adb shell am force-stop "$pkg"
  adb shell am start -W -n "$pkg/$activity" | tee "$results/restart-$width.txt"
  grep -Fq 'Status: ok' "$results/restart-$width.txt"
  for step in {1..15}; do
    if ! capture_ui "$results/reopen-$width.xml"; then sleep 2; continue; fi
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
  if [[ "$(cat "$results/reopen-state-$width.txt")" == login ]]; then
    pos="$(python3 "$helper" "$results/reopen-$width.xml" guest)"
    read -r x y <<< "$pos"
    adb shell input tap "$x" "$y"
  fi
  for step in {1..15}; do
    if capture_ui "$results/reentered-$width.xml" &&
       python3 "$helper" "$results/reentered-$width.xml" home; then break; fi
    sleep 2
  done
  adb exec-out screencap -p > "$results/reentered-$width.png"
  python3 "$helper" "$results/reentered-$width.xml" home
  probe_profile "$results/guest-after-$width.json"
  cmp "$results/guest-before-$width.json" "$results/guest-after-$width.json"
  python3 qa/v317-full-audit/v317-android-ftue/no-returned-story.py "$results/reentered-$width.xml"
  adb logcat -d -s AndroidRuntime:F > "$results/guest-runtime-$width.txt"
  if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game\.v317test' "$results/guest-runtime-$width.txt"; then exit 1; fi
done




