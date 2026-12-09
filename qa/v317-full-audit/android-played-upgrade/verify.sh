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
  "start":r"^al ve savasa basla$",
  "arena":r"^arena$",
  "battle":r"^(⚔\\s*)?savas$",
  "deck-start":r"^(⚔\\s*)?savasa basla$",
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
  if [[ "$mode" == continue ]]; then adb exec-out screencap -p > "$out/v316-played-result-before-continue.png"; fi
  echo "$mode $x $y" >> "$out/v316-played-touches.txt"
  adb shell input tap "$x" "$y"
}
natural_match() {
  local f="$private/old-match.xml" done=no x
  capture_ui "$f"
  for attempt in {1..16}; do
    if capture_ui "$f" && click_ui start "$f"; then done=yes; break; fi
    sleep 2
  done
  adb exec-out screencap -p > "$out/v316-played-match-start.png"
  [[ "$done" == yes ]] || { echo "V316 visible first tutorial entry not found" >&2; return 41; }
  # Accessibility can expose a stale tutorial button while the visible scene is home.
  # Require the actual battle HUD before dragging. Otherwise follow the real Arena UI.
  battle_visible() {
    grep -Eq 'Maç bilgileri|KORİDOR DURUMU|Kor Ateşi · ücretsiz yetenek' "$1" &&
      grep -Eq 'RAKİP PORTALI|Yalnızca kadroya yerleştirdiğin kahramanlar' "$1"
  }
  local live=no
  for attempt in {1..8}; do
    if capture_ui "$f" && battle_visible "$f"; then live=yes; break; fi
    sleep 2
  done
  if [[ "$live" != yes ]]; then
    adb exec-out screencap -p > "$out/v316-played-training-not-live.png"
    # Verified V316 home Arena -> SAVAŞ -> deck SAVAŞA BAŞLA. Never inject a result.
    for step in arena battle deck-start; do
      local clicked=no
      for attempt in {1..10}; do
        if capture_ui "$f"; then
          if battle_visible "$f"; then live=yes; break; fi
          if click_ui "$step" "$f"; then clicked=yes; break; fi
        fi
        sleep 2
      done
      [[ "$live" == yes ]] && break
      [[ "$clicked" == yes ]] || { echo "Cannot reach visible Arena step: $step" >&2; return 44; }
      sleep 3
    done
    for attempt in {1..20}; do
      if capture_ui "$f" && battle_visible "$f"; then live=yes; break; fi
      sleep 2
    done
  fi
  [[ "$live" == yes ]] || { echo "No actual visible battle HUD; refusing blind home-screen gestures" >&2; return 45; }
  cp "$f" "$out/v316-played-live-hud.xml"
  adb exec-out screencap -p > "$out/v316-played-live-hud.png"
  sleep 3
  adb shell input swipe 181 321 227 174 430
  adb exec-out screencap -p > "$out/v316-played-first-card.png"
  done=no
  # Play with normal touches only. The packaged engine, timers, decks and HP are unmodified.
  for ((batch=0;batch<25;batch++)); do
    if capture_ui "$f"; then
      if grep -Eqi 'Zafer|Kazandın|Kaybettin|Mağlubiyet|Yenilgi|Savaş Detayı|Tekrar Oyna' "$f" && click_ui continue "$f"; then
        cp "$f" "$out/v316-played-match-result.xml"
        done=yes
        break
      fi
    fi
    for x in 181 234 287 340 392; do
      adb shell input swipe "$x" 318 227 174 390
    done
    if ((batch%5==0)); then adb exec-out screencap -p > "$out/v316-played-match-$(printf '%02d' "$batch").png"; fi
    sleep 1
  done
  sleep 10
  if [[ "$done" == yes ]]; then
    echo visible-continue > "$out/v316-played-terminal-ui.txt"
  else
    echo no-visible-continue > "$out/v316-played-terminal-ui.txt"
    echo "V317 end controls not visible; inspect the persisted match counter separately." >&2
  fi
  if capture_ui "$f"; then cp "$f" "$out/v316-played-after-match.xml"; fi
  adb exec-out screencap -p > "$out/v316-played-after-match.png"
}
# Real played-profile upgrade on a clean emulator. Never inject a profile.
if adb shell pm path "$pkg" | grep -q '^package:'; then
  echo "Emulator is not clean for $pkg" >&2
  exit 51
fi
adb install "$staging/v316-universal.apk" | tee "$out/install-v316.txt"
grep -Fxq Success "$out/install-v316.txt"
appver | tee "$out/old-version.txt"
grep -Eq 'versionCode=316([[:space:]]|$)' "$out/old-version.txt"
boot old-fresh no
adb shell am force-stop "$pkg"
snapshot old-fresh
python3 - "$out" <<'INITIAL'
import json,sys
from pathlib import Path
a=json.loads((Path(sys.argv[1])/'old-fresh.json').read_text())
assert a['battles']==0 and a['wins']==0 and a['xp']==0 and a['level']==1,a
INITIAL
boot old-ready yes
natural_match
adb shell am force-stop "$pkg"
snapshot old-played
python3 - "$out" <<'PLAYED'
import json,sys
from pathlib import Path
o=Path(sys.argv[1]);a,b=[json.loads((o/(n+'.json')).read_text()) for n in ('old-fresh','old-played')]
assert a['identity_sha256']==b['identity_sha256']
assert b['battles']==a['battles']+1 and b['wins'] in (a['wins'],a['wins']+1) and (b['xp']>a['xp'] or b['credits']>a['credits']), (a,b)
assert (o/'v316-played-terminal-ui.txt').read_text().strip()=='visible-continue'
PLAYED
# Upgrade without uninstalling, clearing data, copying or writing the save.
adb install -r "$staging/v317-universal.apk" | tee "$out/install-v317.txt"
grep -Fxq Success "$out/install-v317.txt"
appver | tee "$out/new-version.txt"
grep -Eq 'versionCode=317([[:space:]]|$)' "$out/new-version.txt"
snapshot after-install-before-launch
python3 - "$out" <<'BEFORE'
import json,sys
from pathlib import Path
o=Path(sys.argv[1]);a,b=[json.loads((o/(n+'.json')).read_text()) for n in ('old-played','after-install-before-launch')]
assert a==b,(a,b)
BEFORE
for label in new-reopen-one new-reopen-two; do
  boot "$label" yes home
  adb shell am force-stop "$pkg"
  snapshot "$label"
done
adb logcat -d -s AndroidRuntime:F > "$out/runtime.txt"
if grep -Eq 'FATAL EXCEPTION|Process: com\.arenaforgepro\.game' "$out/runtime.txt"; then exit 1; fi
python3 - "$out" <<'FINAL'
import json,sys
from pathlib import Path
o=Path(sys.argv[1])
rows=[json.loads((o/(n+'.json')).read_text()) for n in ('old-played','after-install-before-launch','new-reopen-one','new-reopen-two')]
keys=('identity_sha256','level','xp','credits','wins','battles')
assert all(all(x[k]==rows[0][k] for k in keys) for x in rows),rows
assert rows[0]['battles']==1 and rows[0]['wins'] in (0,1) and (rows[0]['xp']>0 or rows[0]['credits']>250)
report={'played_v316':True,'same_signature_upgrade':True,'preserved_played_profile':True,'two_reopens':True,'rows':rows,'scope':'Offline Android KVM, disposable signer; not physical Play-signed device or live Google account'}
(o/'played-upgrade-verdict.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
FINAL
