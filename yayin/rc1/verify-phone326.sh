#!/usr/bin/env bash
# Check the actual signed phone APK against the private bundle and referee.
set -euo pipefail
dir=$(realpath "$1")
bt=${ANDROID_HOME:?}/build-tools/36.0.0
apk=$dir/ArenaForgePro-3.60.326-test.apk
aab=$dir/ArenaForgePro-3.60.326-unsigned.aab
"$bt/apksigner" verify --verbose --print-certs "$apk"
"$bt/zipalign" -c 4 "$apk"
info=$("$bt/aapt" dump badging "$apk")
head -n1 <<<"$info"
grep -Fq "package: name='com.arenaforgepro.game.v326test' versionCode='326' versionName='3.60.326-test'" <<<"$info"
"$bt/aapt" dump xmltree "$apk" AndroidManifest.xml | grep -F 'com.arenaforgepro.game.v326test' | grep 'scheme'
python3 -I - "$dir" "$apk" "$aab" <<'PY'
import sys, hashlib, zipfile
from pathlib import Path
root=Path(sys.argv[1])
def check(path, digest):
    data=path.read_bytes()
    if hashlib.sha256(data).hexdigest()!=digest: raise ValueError(path)
    return data
html=check(root/'index.html','bcd7f00e339883499fba614eb1c5e0ba45a8d32c272341adcb5dbc6a45ca119b')
check(root/'referee.html','5c193801a154a9def389f9224a9ac2f95e8a85ba7502f6f0f0cf376009b9795f')
for f,prefix in zip(sys.argv[2:],['','base/']):
    with zipfile.ZipFile(f) as z:
        if len(z.namelist())!=len(set(z.namelist())) or z.testzip() or z.read(prefix+'assets/www/index.html')!=html:
            raise ValueError(f)
print('APK and AAB embedded HTML verified')
PY
sha256sum "$apk" "$aab" "$dir/index.html" "$dir/referee.html"
