#!/usr/bin/env bash
set -euo pipefail
width="${1:?width}"
ws="${RUNNER_TEMP:?runner}"
pkg=com.arenaforgepro.game
activity=com.arenaforgepro.game.GameActivity
out=upgrade-evidence
mkdir -p "$out"
private="$(mktemp -d)"
trap 'rm -rf -- "$private"' EXIT
ui=qa/v317-full-audit/v317-exact-android/ui-point.py
screen=qa/v317-full-audit/c04-emulator-result/screen_ready.py
reader=qa/v317-full-audit/android-release-upgrade/profile.py
staging="$RUNNER_TEMP/v316-verified"
adb root | tee "$out/adb-root.txt"
adb wait-for-device
[[ "$(adb shell id -u | tr -d '\r')" == 0 ]]
adb shell wm density 160
adb shell wm size "360x$width"
adb shell cmd connectivity airplane-mode enable
adb shell svc wifi disable
for attempt in {1..20}; do
  adb shell dumpsys connectivity > "$private/connectivity.txt"
  if grep -Eq '^Active default network: (none|null)[[:space:]]*$' "$private/connectivity.txt"; then break; fi
  sleep 1
done
grep -E '^Active default network: (none|null)[[:space:]]*$' "$private/connectivity.txt" | tee "$out/offline.txt"
adb logcat -c
capture_ui() {
  local dest="$1" remote=/sdcard/arena-upgrade-window.xml
  rm -f -- "$dest"
  adb shell rm -f "$remote"
  timeout 18 adb shell uiautomator dump "$remote" >/dev/null || return 1
  adb pull "$remote" "$dest" >/dev/null 2>&1 || return 1
  python3 -c 'import sys,xml.etree.ElementTree as E; assert E.parse(sys.argv[1]).getroot().tag=="hierarchy"' "$dest" 2>/dev/null
}
appver() {
  adb shell dumpsys package "$pkg" | grep -m1 'versionCode='
}
boot() {
  local stage="$1" allow_home="$2"
  adb shell am start -W -n "$pkg/$activity" | tee "$out/$stage-activity.txt"
  grep -Fxq 'Status: ok' "$out/$stage-activity.txt"
  local f="$private/$stage-window.xml" seen=no
  for ((i=0;i<14;i++)); do
    if capture_ui "$f"; then
      if [[ "$allow_home" == yes ]] && python3 "$ui" "$f" home; then seen=home; break; fi
      if python3 "$screen" "$f" && python3 "$ui" "$f" guest > "$out/$stage-tap.txt"; then
        local x y
        read -r x y < "$out/$stage-tap.txt"
        adb shell input tap "$x" "$y"
        seen=guest
        break
      fi
    fi
    sleep 2
  done
  echo "$seen" > "$out/$stage-entry.txt"
  adb exec-out screencap -p > "$out/$stage-entry.png"
  [[ "$seen" != no ]]
  # The WebView asynchronously flushes localStorage. Do not kill it before it does.
  sleep 9
  local visible=no
  for ((i=0;i<10;i++)); do
    if capture_ui "$f" && ! python3 "$screen" "$f" && grep -Eq 'Desteler|DESTELER|Yolculuk|ALİZE|Alize|SAVAŞ|Arena|KORVAYN|Korvayn' "$f" && ! grep -Fq 'Oyun açılamadı' "$f"; then
      cp "$f" "$out/$stage-open.xml"; visible=yes; break
    fi
    sleep 2
  done
  adb exec-out screencap -p > "$out/$stage-open.png"
  [[ "$visible" == yes ]]
}
snapshot() {
  local label="$1" db dest
  db="$(adb shell "find /data/user/0/$pkg/app_webview -type d -path '*/Local Storage/leveldb'" | tr -d '\r')"
  [[ "$db" == /data/user/0/"$pkg"/app_webview/* && "$db" != *$'\n'* && "$db" == */leveldb ]]
  dest="$private/$label-ldb"
  adb pull "$db" "$dest" >/dev/null
  [[ -f "$dest/CURRENT" ]]
  /usr/bin/python3 "$reader" "$dest" "$out/$label.json"
}
adb install "$staging/v316-universal.apk" | tee "$out/install-v316.txt"
grep -Fxq Success "$out/install-v316.txt"
appver | tee "$out/version-before.txt"
grep -Eq 'versionCode=316([[:space:]]|$)' "$out/version-before.txt"
boot before no
adb shell am force-stop "$pkg"
snapshot before
adb install -r "$staging/v317-universal.apk" | tee "$out/install-v317.txt"
grep -Fxq Success "$out/install-v317.txt"
appver | tee "$out/version-after.txt"
grep -Eq 'versionCode=317([[:space:]]|$)' "$out/version-after.txt"
snapshot immediately-after-install
cmp "$out/before.json" "$out/immediately-after-install.json"
boot after yes
adb shell am force-stop "$pkg"
snapshot after-reopen
boot reopen yes
adb shell am force-stop "$pkg"
snapshot second-reopen
adb logcat -d -s AndroidRuntime:F > "$out/runtime.txt"
if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game' "$out/runtime.txt"; then exit 1; fi
python3 - "$out" <<'PY'
import json,sys
from pathlib import Path
d=Path(sys.argv[1])
rows=[json.loads((d/(label+'.json')).read_text()) for label in ('before','immediately-after-install','after-reopen','second-reopen')]
assert rows[0]==rows[1]
keys=('identity_sha256','level','xp','credits','wins','battles')
assert all(all(row[k]==rows[0][k] for k in keys) for row in rows),rows
print(json.dumps({'real_upgrade':'316->317','same_guest_and_counters_after_two_launches':True,'release_shape_test_signer_only':True,'scope':'offline Android KVM, real guest startup and saved counters, not a completed match or physical Play-signed migration'},indent=2))
PY
