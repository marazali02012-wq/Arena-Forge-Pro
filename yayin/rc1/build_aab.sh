#!/bin/bash
# RC1 unsigned release AAB from the private RC HTML. Never uploads anywhere; signing and Play upload belong to the owner.
# usage: ANDROID_HOME=… BUNDLETOOL=…/bundletool-all-1.18.3.jar yayin/rc1/build_aab.sh RC_OUT_DIR VERSION_CODE
# Checks mirror Astra's sunucu/qa/android.py: package, versionCode/versionName, compile/min/target SDK, no signature
# entries, bundled index.html and launch image byte-identical to the staged sources.
set -euo pipefail
OUT=$(readlink -f "$1"); CODE=$2; R=$(cd "$(dirname "$0")/../.." && pwd)
# QA-only pin: a new release/version must be rebuilt and independently re-pinned.
umask 077
[[ "$CODE" = 324 ]] || { echo "wrong QA versionCode" >&2; exit 1; }
HTML=$OUT/index.html
PIN=a02d7bb962c263f5c4e71d76149d4f9615b18883c9b6456adbfb0552570f409f
TARGET=$OUT/ArenaForgePro-3.60.$CODE-QA-unsigned.aab
[[ -f "$HTML" && "$(sha256sum "$HTML" | cut -d' ' -f1)" = "$PIN" ]] || { echo "wrong pinned QA HTML" >&2; exit 1; }
[[ ! -e "$TARGET" && ! -L "$TARGET" ]] || { echo "QA output already exists" >&2; exit 1; }
[[ -d "${ANDROID_HOME:-}" && -f "${BUNDLETOOL:-}" ]] || { echo "Android SDK or Bundletool missing" >&2; exit 1; }
TMP=$(mktemp -d "$OUT/.android-qa.XXXXXXXX"); trap 'rm -rf "$TMP"' EXIT
STAGE=$TMP/android; mkdir -p "$STAGE"
cp -r "$R/app" "$R/gradle" "$R/gradlew" "$R/settings.gradle" "$R/gradle.properties" "$STAGE/"
rm -rf "$STAGE/app/build"; cp "$HTML" "$STAGE/app/src/main/assets/www/index.html"
HTML=$STAGE/app/src/main/assets/www/index.html
[[ "$(sha256sum "$HTML" | cut -d' ' -f1)" = "$PIN" ]] || { echo "staged HTML hash mismatch" >&2; exit 1; }
echo "versionCode=$CODE" > "$STAGE/version.properties"; echo "sdk.dir=$ANDROID_HOME" > "$STAGE/local.properties"
(cd "$STAGE" && chmod +x gradlew && ./gradlew --no-daemon -q bundleRelease)
AAB=$STAGE/app/build/outputs/bundle/release/app-release.aab
java -jar "$BUNDLETOOL" validate --bundle="$AAB" >/dev/null
python3 -I - "$AAB" "$HTML" "$STAGE" "$CODE" "$BUNDLETOOL" "$PIN" <<'PY'
import sys, zipfile, subprocess, hashlib, xml.etree.ElementTree as ET
aab, html, stage, code, jar, pin = sys.argv[1:]
raw = open(html, 'rb').read()
assert hashlib.sha256(raw).hexdigest() == pin, 'staged HTML changed'
for marker in (b'<meta name="afp-build" content="v3.60.324" />', b'<title>Arena Forge Pro v3.60.324</title>'):
    assert raw.count(marker) == 1, 'version stamp mismatch'
m = ET.fromstring(subprocess.check_output(['java', '-jar', jar, 'dump', 'manifest', '--bundle=' + aab], stderr=subprocess.DEVNULL))
ns = '{http://schemas.android.com/apk/res/android}'
assert m.get('package') == 'com.arenaforgepro.game'
assert m.get(ns + 'versionCode') == code and m.get(ns + 'versionName') == '3.60.' + code
assert m.get(ns + 'compileSdkVersion') == '36'
sdk = m.find('uses-sdk'); assert sdk.get(ns + 'minSdkVersion') == '24' and sdk.get(ns + 'targetSdkVersion') == '36'
with zipfile.ZipFile(aab) as z:
    assert z.testzip() is None and len(set(z.namelist())) == len(z.namelist())
    assert not any(n.upper().startswith('META-INF/') and n.upper().endswith(('.RSA', '.DSA', '.EC', '.SF')) for n in z.namelist())
    assert z.read('base/assets/www/index.html') == raw
    assert z.read('base/assets/launch/war-arena.webp') == open(stage + '/app/src/main/assets/launch/war-arena.webp', 'rb').read()
print('verified unsigned AAB', hashlib.sha256(open(aab, 'rb').read()).hexdigest())
PY
chmod 600 "$AAB"
# Same filesystem, exclusive hard link: never overwrite an existing output.
ln -T "$AAB" "$TARGET"
sha256sum "$TARGET"
