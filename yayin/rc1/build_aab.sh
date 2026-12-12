#!/bin/bash
# RC1 unsigned release AAB from the private RC HTML. Never uploads anywhere; signing and Play upload belong to the owner.
# usage: ANDROID_HOME=… BUNDLETOOL=…/bundletool-all-1.18.3.jar yayin/rc1/build_aab.sh RC_OUT_DIR VERSION_CODE
# Checks mirror Astra's sunucu/qa/android.py: package, versionCode/versionName, compile/min/target SDK, no signature
# entries, bundled index.html and launch image byte-identical to the staged sources.
set -euo pipefail
OUT=$(readlink -f "$1"); CODE=$2; R=$(cd "$(dirname "$0")/../.." && pwd)
[[ "$CODE" =~ ^[0-9]+$ ]] && (( CODE > 316 )) || { echo "versionCode must be > 316"; exit 1; }
HTML=$OUT/index.html; grep -q "v3.60.$CODE" "$HTML" || { echo "RC HTML is not stamped v3.60.$CODE"; exit 1; }
STAGE=$(mktemp -d)/android; mkdir -p "$STAGE"
cp -r "$R/app" "$R/gradle" "$R/gradlew" "$R/settings.gradle" "$R/gradle.properties" "$STAGE/"
rm -rf "$STAGE/app/build"; cp "$HTML" "$STAGE/app/src/main/assets/www/index.html"
echo "versionCode=$CODE" > "$STAGE/version.properties"; echo "sdk.dir=$ANDROID_HOME" > "$STAGE/local.properties"
(cd "$STAGE" && chmod +x gradlew && ./gradlew --no-daemon -q bundleRelease)
AAB=$STAGE/app/build/outputs/bundle/release/app-release.aab
java -jar "$BUNDLETOOL" validate --bundle="$AAB" >/dev/null
python3 - "$AAB" "$HTML" "$STAGE" "$CODE" "$BUNDLETOOL" <<'PY'
import sys, zipfile, subprocess, hashlib, xml.etree.ElementTree as ET
aab, html, stage, code, jar = sys.argv[1:]
m = ET.fromstring(subprocess.check_output(['java', '-jar', jar, 'dump', 'manifest', '--bundle=' + aab], stderr=subprocess.DEVNULL))
ns = '{http://schemas.android.com/apk/res/android}'
assert m.get('package') == 'com.arenaforgepro.game'
assert m.get(ns + 'versionCode') == code and m.get(ns + 'versionName') == '3.60.' + code
assert m.get(ns + 'compileSdkVersion') == '36'
sdk = m.find('uses-sdk'); assert sdk.get(ns + 'minSdkVersion') == '24' and sdk.get(ns + 'targetSdkVersion') == '36'
with zipfile.ZipFile(aab) as z:
    assert z.testzip() is None and len(set(z.namelist())) == len(z.namelist())
    assert not any(n.upper().startswith('META-INF/') and n.upper().endswith(('.RSA', '.DSA', '.EC', '.SF')) for n in z.namelist())
    assert z.read('base/assets/www/index.html') == open(html, 'rb').read()
    assert z.read('base/assets/launch/war-arena.webp') == open(stage + '/app/src/main/assets/launch/war-arena.webp', 'rb').read()
print('verified unsigned AAB', hashlib.sha256(open(aab, 'rb').read()).hexdigest())
PY
cp "$AAB" "$OUT/ArenaForgePro-3.60.$CODE-unsigned.aab"
sha256sum "$OUT/ArenaForgePro-3.60.$CODE-unsigned.aab"
