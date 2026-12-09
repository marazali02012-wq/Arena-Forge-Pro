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
click_ui() {
  local mode="$1" xml="$2" point x y
  point="$(python3 - "$mode" "$xml" <<'PICK'
import re,sys,unicodedata
import xml.etree.ElementTree as E

def norm(s):
    return " ".join("".join(c for c in unicodedata.normalize("NFKD",s.casefold().replace("ı","i")) if not unicodedata.combining(c)).split())

mode,path=sys.argv[1:]
patterns={
  "next":r"^sonraki mod sayfasi$",
  "tower":r"^doruk kulesi(?:\s*·.*| ekranini ac)?$",
  "start":r"^(?:kat\s+1\s*[—–-]?\s*savas(?:\s*100 katli kule)?|(?:🗼\s*)?kuleye tirman|(?:⚔[️]?\s*)?savasa basla)$",
  "continue":r"^devam\s*[»›>]*$",
}
pts=[]
for n in E.parse(path).iter("node"):
    if n.get("clickable")!="true": continue
    p=list(map(int,re.findall(r"[0-9]+",n.get("bounds",""))))
    if len(p)!=4 or p[2]<=p[0] or p[3]<=p[1]: continue
    labels=(norm(n.get("text","")),norm(n.get("content-desc","")))
    if any(re.fullmatch(patterns[mode],s) for s in labels):
        x,y,X,Y=p
        pts.append(((X-x)*(Y-y),(x+X)//2,(y+Y)//2))
if not pts: sys.exit(1)
_,x,y=min(pts)
print(x,y)
PICK
)" || return 1
  read -r x y <<< "$point"
  if [[ "$mode" == continue ]]; then adb exec-out screencap -p > "$out/v316-result-before-continue.png"; fi
  echo "$mode $x $y" >> "$out/v316-touches.txt"
  adb shell input tap "$x" "$y"
}
natural_match() {
  local f="$private/old-match.xml" done=no x
  capture_ui "$f"
  click_ui next "$f"
  for attempt in {1..10}; do
    if capture_ui "$f" && click_ui tower "$f"; then done=yes; break; fi
    sleep 1
  done
  adb exec-out screencap -p > "$out/v316-doruk-entry.png"
  [[ "$done" == yes ]] || { echo "Doruk tile not reached via UI" >&2; return 41; }
  done=no
  for attempt in {1..12}; do
    if capture_ui "$f" && click_ui start "$f"; then done=yes; break; fi
    sleep 2
  done
  adb exec-out screencap -p > "$out/v316-match-start.png"
  [[ "$done" == yes ]]
  done=no
  # Play with normal touches only. The packaged engine, timers, decks and HP are unmodified.
  for ((batch=0;batch<25;batch++)); do
    if capture_ui "$f"; then
      if grep -Eqi 'Zafer|Mağlubiyet|Yenilgi|Savaş Detayı|Tekrar Oyna' "$f" && click_ui continue "$f"; then
        cp "$f" "$out/v316-match-result.xml"
        done=yes
        break
      fi
    fi
    for x in 220 263 307 350 395; do
      adb shell input swipe "$x" 318 235 "$((90+45*(batch%3)))" 390
    done
    if ((batch%5==0)); then adb exec-out screencap -p > "$out/v316-match-$(printf '%02d' "$batch").png"; fi
    sleep 1
  done
  sleep 10
  if [[ "$done" == yes ]]; then
    echo visible-continue > "$out/v316-terminal-ui.txt"
  else
    echo no-visible-continue > "$out/v316-terminal-ui.txt"
    echo "V316 end controls not visible; inspect the persisted match counter separately." >&2
  fi
  if capture_ui "$f"; then cp "$f" "$out/v316-after-match.xml"; fi
  adb exec-out screencap -p > "$out/v316-after-match.png"
}
adb install "$staging/v316-universal.apk" | tee "$out/install-v316.txt"
grep -Fxq Success "$out/install-v316.txt"
appver | tee "$out/version-before.txt"
grep -Eq 'versionCode=316([[:space:]]|$)' "$out/version-before.txt"
boot before no home
adb shell am force-stop "$pkg"
snapshot old-fresh
boot old-match-ready yes home
natural_match
adb shell am force-stop "$pkg"
snapshot before
python3 - "$out/old-fresh.json" "$out/before.json" <<'CHECK'
import json,sys
a,b=[json.load(open(f)) for f in sys.argv[1:]]
assert b['identity_sha256']==a['identity_sha256'],'V316 guest changed before upgrade'
assert b['battles']==a['battles']+1, f"no precisely one V316 battle saved: {a['battles']} → {b['battles']}; no upgrade verdict"
print("V316 genuine pre-upgrade battle saved")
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
keys=('identity_sha256','level','xp','credits','wins','battles')
assert all(all(row[k]==rows[0][k] for k in keys) for row in rows),rows
print(json.dumps({'real_upgrade':'316->317','same_progressed_guest_and_counters_after_two_launches':True,'release_shape_test_signer_only':True,'scope':'offline Android KVM, completed V316 Doruk match verified by saved battle counter independent of old result controls, persisted progression and directly reached home after guest authentication; not physical Play-signed migration'},indent=2))
PY
