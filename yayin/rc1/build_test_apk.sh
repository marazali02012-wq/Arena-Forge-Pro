#!/bin/bash
# RC test APK (debug build type): separate package com.arenaforgepro.game.v<CODE>test, versionName 3.60.<CODE>-test,
# signed with the local Android debug key. It installs next to the Play app and can never update or replace it.
# usage: ANDROID_HOME=… yayin/rc1/build_test_apk.sh RC_OUT_DIR VERSION_CODE
set -euo pipefail
umask 077
OUT=$(readlink -f "$1"); CODE=$2; R=$(cd "$(dirname "$0")/../.." && pwd)
[[ "$CODE" =~ ^[0-9]+$ ]] && (( CODE > 316 )) || { echo "versionCode must be > 316"; exit 1; }
HTML=$OUT/index.html; grep -q "v3.60.$CODE" "$HTML" || { echo "RC HTML is not stamped v3.60.$CODE"; exit 1; }
[[ -d "${ANDROID_HOME:-}" ]] || { echo "Android SDK missing" >&2; exit 1; }
STAGE=$(mktemp -d)/android; mkdir -p "$STAGE"
cp -r "$R/app" "$R/gradle" "$R/gradlew" "$R/settings.gradle" "$R/gradle.properties" "$STAGE/"
PIN=$(sha256sum "$HTML" | cut -d' ' -f1); TARGET="$OUT/ArenaForgePro-3.60.$CODE-test.apk"
[[ ! -e "$TARGET" ]] || { echo "APK output already exists: $TARGET" >&2; exit 1; }
rm -rf "$STAGE/app/build"; cp "$HTML" "$STAGE/app/src/main/assets/www/index.html"
echo "versionCode=$CODE" > "$STAGE/version.properties"; echo "sdk.dir=$ANDROID_HOME" > "$STAGE/local.properties"
(cd "$STAGE" && chmod +x gradlew && ./gradlew --no-daemon -q assembleDebug)
APK=$STAGE/app/build/outputs/apk/debug/app-debug.apk
BT=$(ls -d "$ANDROID_HOME"/build-tools/* | sort -V | tail -1)
"$BT/apksigner" verify --print-certs "$APK" | grep -E 'Signer #1 certificate (DN|SHA-256)'
BADGE=$("$BT/aapt2" dump badging "$APK"); PKGLINE=$(printf '%s\n' "$BADGE" | sed -n 1p); echo "$PKGLINE"
[[ "$PKGLINE" == *"package: name='com.arenaforgepro.game.v${CODE}test' versionCode='$CODE' versionName='3.60.$CODE-test'"* ]]
python3 -I - "$APK" "$HTML" "$PIN" <<'PY'
import sys, zipfile, hashlib
apk, html, pin = sys.argv[1:]
raw = open(html, 'rb').read(); assert hashlib.sha256(raw).hexdigest() == pin
with zipfile.ZipFile(apk) as z:
    assert z.testzip() is None
    assert z.read('assets/www/index.html') == raw
print('verified test APK', hashlib.sha256(open(apk, 'rb').read()).hexdigest())
PY
cp "$APK" "$TARGET"; chmod 600 "$TARGET"; sha256sum "$TARGET"
