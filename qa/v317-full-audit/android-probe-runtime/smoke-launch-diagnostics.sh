#!/usr/bin/env bash
set -euo pipefail
r="$(cd -- "$(dirname -- "$0")" && pwd)"
adb="$r/sdk/platform-tools/adb"
d="$r/results-launch-diagnostics"; mkdir -p "$d"
pkg=com.arenaforgepro.game.v317test
apk="$r/../v317-exact-android/project/app/build/outputs/apk/debug/app-debug.apk"
outsha='ca09805400627e57672a745e2fc94dbc3c65ab4cd063cba88f349bd9e9ae9fd6'
printf '%s  %s\n' "$outsha" "$apk" | sha256sum -c -
serial=emulator-5558
a(){ "$adb" -s "$serial" "$@"; }
for ((n=0;n<90;n++)); do
 boot="$(timeout 8 "$adb" -s "$serial" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r' || true)"
 if [[ "$boot" = 1 ]]; then break; fi
 if ((n%10==0)); then
  printf 'Android boot wait %ds: %s\n' "$((n*3))" "${boot:-not completed}"
  "$adb" devices -l || true
 fi
 if grep -q 'PANIC:\|ERROR .*CPU\|FATAL\|invalid option' "$r/emulator-launch-diagnostics.log";then tail -n 35 "$r/emulator-compatible.log"; exit 3;fi
 sleep 3
done
[[ "$(timeout 8 "$adb" -s "$serial" shell getprop sys.boot_completed | tr -d '\r')" = 1 ]]
a shell getprop ro.build.version.sdk > "$d/api.txt"
a shell dumpsys webviewupdate > "$d/webview.txt"
a shell cmd connectivity airplane-mode enable > "$d/airplane-command.txt" 2>&1 || true
a shell svc wifi disable > "$d/wifi-command.txt" 2>&1 || true
a shell settings get global airplane_mode_on > "$d/airplane.txt"
a shell settings get global wifi_on > "$d/wifi.txt"
a shell dumpsys connectivity > "$d/connectivity.txt"
# Isolation is a separate evidence gate, never a precondition for APK installation.
if grep -Fxq 1 "$d/airplane.txt" && grep -Fxq 0 "$d/wifi.txt" &&
   grep -Eq 'Active default network: (none|null)' "$d/connectivity.txt"; then
  printf 'offline confirmed\n' > "$d/network-gate.txt"
else
  printf 'offline not proven; do not label guest test offline\n' > "$d/network-gate.txt"
fi
a shell input keyevent 82 || true
a shell wm density 160
a shell wm size 360x740
if ! a shell pm path "$pkg" > "$d/installed-path.txt" || ! grep -q '^package:' "$d/installed-path.txt"; then
 a install "$apk" | tee "$d/repair-install.txt"
 grep -Fxq Success "$d/repair-install.txt"
fi
base="$(sed -n '1s/^package://p' "$d/installed-path.txt" | tr -d '\r')"
if [[ -n "$base" ]]; then
 a shell sha256sum "$base" > "$d/installed-sha.txt"
 grep -Fq "$outsha" "$d/installed-sha.txt"
fi
a shell dumpsys package "$pkg" | grep -E 'versionCode=|versionName=' > "$d/package-resumed.txt"
a logcat -c
a shell am force-stop "$pkg"
a shell am start -n "$pkg/com.arenaforgepro.game.GameActivity" | tee "$d/start-request.txt"
ui(){
 a shell rm -f /sdcard/arena-v317-probe.xml
 a shell uiautomator dump /sdcard/arena-v317-probe.xml >/dev/null 2>&1 &&
 a exec-out cat /sdcard/arena-v317-probe.xml > "$1" && test -s "$1"
}
shot(){ a exec-out screencap -p >"$d/$1.png"; }
for n in $(seq 1 16); do
 if ui "$d/login.xml" && python "$r/../v317-exact-emulator-pass/ui-point.py" "$d/login.xml" guest > "$d/pos.txt"; then break;fi
 if (( n == 1 || n == 4 || n == 8 || n == 12 || n == 16 )); then
  a shell pidof "$pkg" >"$d/pid-$n.txt" || true
  a shell dumpsys activity activities | grep -E 'topResumedActivity|mResumedActivity|com.arenaforgepro.game.v317test' >"$d/activity-$n.txt" || true
  a logcat -d -s AndroidRuntime:E ActivityTaskManager:I chromium:I >"$d/logcat-$n.txt" || true
  shot "opening-$n" || true
 fi
 sleep 4
done
shot login
a logcat -d -s AndroidRuntime:E ActivityTaskManager:I chromium:I >"$d/login-runtime.txt"
test -s "$d/pos.txt"
read -r x y < "$d/pos.txt"
a shell input tap "$x" "$y"
for n in $(seq 1 12); do
 if ui "$d/story.xml" && python "$r/../v317-exact-emulator-pass/ui-point.py" "$d/story.xml" skip > "$d/skip.txt"; then break;fi
 sleep 1
done
shot story
read -r x y < "$d/skip.txt"
a shell input tap "$x" "$y"
for n in $(seq 1 12); do
 if ui "$d/gift.xml" && python "$r/label-point.py" "$d/gift.xml" 'savasa basla' > "$d/go.txt"; then break;fi
 sleep 1
done
shot gift
read -r x y < "$d/go.txt"
a shell input tap "$x" "$y"
for n in $(seq 1 15); do
 if ui "$d/training.xml" && python "$r/label-point.py" "$d/training.xml" 'yerlestir' >"$d/training-label.txt"; then break;fi
 sleep 1
done
shot training
a logcat -d -s AndroidRuntime:F > "$d/runtime.txt"
! grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game\.v317test' "$d/runtime.txt"
test -s "$d/training-label.txt"
