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
reader=qa/v317-full-audit/android-progressed-upgrade/profile.py
route=qa/v317-full-audit/android-progressed-upgrade/route.py
vision=qa/v317-full-audit/android-visible-gate/visible.py
[[ "$width" == 800 ]]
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
adb shell getprop ro.build.version.sdk > "$out/android-api.txt"
adb shell dumpsys webviewupdate > "$out/webview.txt"
adb shell dumpsys window displays > "$out/displays.txt"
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
  local stage="$1" allow_home="$2" expected="${3:-any}"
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
      if [[ "$expected" == tutorial ]]; then
        if python3 "$route" entry "$f" >/dev/null; then
          # No dependence on the base/underlay semantic XML.
          cp "$f" "$out/$stage-open.xml"; visible=yes; break
        fi
        sleep 2
        continue
      fi
      if [[ "$expected" == home ]] && { ! python3 "$ui" "$f" home || grep -Fqi 'AL VE SAVAŞA BAŞLA' "$f"; }; then
        cp "$f" "$out/$stage-intermediate.xml"
        if grep -Fqi 'AL VE SAVAŞA BAŞLA' "$f"; then
          adb exec-out screencap -p > "$out/$stage-training-replayed.png"
          echo "RED: More than a new-account fixture: completed V316 match but V317 offered first tutorial" >&2
          return 43
        fi
        sleep 2
        continue
      fi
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
natural_tutorial() {
  local f="$private/old-tutorial.xml" line action x y dx dy deployed=no
  local started=no done=no
  for attempt in {1..14}; do
    adb exec-out screencap -p > "$private/before-xml.png"
    if capture_ui "$f" && line="$(python3 "$route" entry "$f")"; then
      read -r action x y <<< "$line"
      [[ "$action" == start ]]
      stamp="$(printf '%02d' "$attempt")"
      cp "$f" "$out/v316-gift-$stamp.xml"
      cp "$private/before-xml.png" "$out/v316-gift-$stamp-before.png"
      adb exec-out screencap -p > "$out/v316-gift-$stamp-after.png"
      printf 'sample=%s center=%s,%s\n' "$stamp" "$x" "$y" >> "$out/visual-ocr.txt"
      if ! /usr/bin/python3 "$vision" "$out/v316-gift-$stamp-after.png" "$x" "$y" >> "$out/visual-ocr.txt"; then
        echo 'XML button not confirmed by pixels; no tap' >> "$out/visual-ocr.txt"
        sleep 2
        continue
      fi
      cp "$f" "$out/v316-visible-gift.xml"
      cp "$out/v316-gift-$stamp-after.png" "$out/v316-visible-gift.png"
      printf '%s\n' "$line" >> "$out/v316-touches.txt"
      adb shell input tap "$x" "$y"
      started=yes
      break
    fi
    sleep 2
  done
  [[ "$started" == yes ]] || { echo "V316 gift not confirmed in a real screenshot; no upgrade verdict" >&2; return 41; }
  local i
  for ((i=0;i<42;i++)); do
    if capture_ui "$f" && line="$(python3 "$route" battle "$f")"; then
      read -r action x y dx dy <<< "$line"
      case "$action" in
        drag)
          if [[ "$deployed" == yes ]]; then echo "Unexpected step regression after deployment" >&2; return 44; fi
          cp "$f" "$out/v316-before-card.xml"
          adb exec-out screencap -p > "$out/v316-before-card.png"
          printf '%s\n' "$line" >> "$out/v316-touches.txt"
          adb shell input swipe "$x" "$y" "$dx" "$dy" 550
          ;;
        deployed)
          deployed=yes
          cp "$f" "$out/v316-card-deployed.xml"
          adb exec-out screencap -p > "$out/v316-card-deployed.png"
          ;;
        continue)
          [[ "$deployed" == yes ]] || { echo "No visible proof of actual tutorial card deployment" >&2; return 45; }
          cp "$f" "$out/v316-victory.xml"
          adb exec-out screencap -p > "$out/v316-victory.png"
          printf '%s\n' "$line" >> "$out/v316-touches.txt"
          adb shell input tap "$x" "$y"
          done=yes
          break
          ;;
        unexpected-gift)
          cp "$f" "$out/v316-post-tap-gift.xml"
          adb exec-out screencap -p > "$out/v316-post-tap-gift.png"
          if ((i>=5)); then echo "V316 did not leave tutorial after verified visible tap; no upgrade verdict" >&2; return 42; fi
          ;;
        victory-no-continue)
          cp "$f" "$out/v316-victory-no-continue.xml"
          adb exec-out screencap -p > "$out/v316-victory-no-continue.png"
          ;;
      esac
    fi
    if ((i%8==0)); then adb exec-out screencap -p > "$out/v316-watch-$(printf '%02d' "$i").png"; fi
    sleep 2
  done
  [[ "$done" == yes ]] || { echo "V316 natural tutorial victory/Continue not verified" >&2; return 40; }
  sleep 10
  adb exec-out screencap -p > "$out/v316-after-tutorial.png"
}
if adb shell pm path "$pkg" | grep -q '^package:'; then
  echo "Expected a disposable clean emulator; refusing to replace existing profile" >&2; exit 51
fi
adb install "$staging/v316-universal.apk" | tee "$out/install-v316.txt"
grep -Fxq Success "$out/install-v316.txt"
appver | tee "$out/version-before.txt"
grep -Eq 'versionCode=316([[:space:]]|$)' "$out/version-before.txt"
boot before no tutorial
adb shell am force-stop "$pkg"
snapshot old-fresh
boot old-match-ready yes tutorial
natural_tutorial
adb shell am force-stop "$pkg"
snapshot before
python3 - "$out/old-fresh.json" "$out/before.json" <<'CHECK'
import json,sys
a,b=[json.load(open(f)) for f in sys.argv[1:]]
assert b['identity_sha256']==a['identity_sha256'],'V316 guest changed before upgrade'
assert b['battles']==a['battles']+1, f"no precisely one V316 battle saved: {a['battles']} → {b['battles']}; no upgrade verdict"
assert b['wins']==a['wins']+1, 'V316 true tutorial victory not preserved'
assert b['xp']>a['xp'] and b['credits']>a['credits'], 'V316 tutorial rewards not preserved'
assert b['ftue_done'] is True and b['ftue_stage']==3, 'V316 completion not persisted'
print("V316 genuine first tutorial victory, rewards and completion saved")
CHECK
adb install -r "$staging/v317-universal.apk" | tee "$out/install-v317.txt"
grep -Fxq Success "$out/install-v317.txt"
appver | tee "$out/version-after.txt"
grep -Eq 'versionCode=317([[:space:]]|$)' "$out/version-after.txt"
snapshot immediately-after-install
cmp "$out/before.json" "$out/immediately-after-install.json"
boot after yes home
adb shell am force-stop "$pkg"
snapshot after-reopen
boot reopen yes home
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
keys=('identity_sha256','level','xp','credits','wins','battles','ftue_done','ftue_stage','origin')
assert all(all(row[k]==rows[0][k] for k in keys) for row in rows),rows
print(json.dumps({'real_upgrade':'316->317','same_progressed_guest_and_counters_after_two_launches':True,'release_shape_test_signer_only':True,'scope':'offline Android KVM, completed V316 tutorial with native touches, visible victory, persisted completion and rewards, persisted progression and directly reached home after guest authentication; not physical Play-signed migration'},indent=2))
PY
