#!/usr/bin/env bash
set -euo pipefail
cd "${AFP_ROOT:?}"
apk=dist/ArenaForgePro_V310_TEST.apk
aab=dist/ArenaForgePro_V310_IMZASIZ.aab
tools="${ANDROID_HOME:?}/build-tools/36.0.0"
mkdir -p dist evidence
cp app/build/outputs/apk/debug/app-debug.apk "$apk"
cp app/build/outputs/bundle/release/app-release.aab "$aab"
sha256sum "$apk" "$aab" | tee evidence/SHA256SUMS
"$tools/apksigner" verify --verbose --print-certs "$apk" | tee evidence/apk-signature.txt
"$tools/zipalign" -c -P 16 4 "$apk"
"$tools/aapt2" dump badging "$apk" | tee evidence/apk-manifest.txt
java -jar "${BUNDLETOOL:?}" validate --bundle="$aab" | tee evidence/bundle-validation.txt
java -jar "${BUNDLETOOL:?}" dump manifest --bundle="$aab" --module=base > evidence/aab-manifest.xml
python - <<'PY'
from pathlib import Path
import hashlib, json, xml.etree.ElementTree as E, zipfile
dist=Path('dist')
aab=next(dist.glob('*.aab')); apk=next(dist.glob('*.apk'))
H=lambda b:hashlib.sha256(b).hexdigest()
base=Path('candidate.html').read_bytes()
assert H(base)=='98790543609267e94e9042f894effc8a4407f9ad64eb30e660453581eed84b9b'
expected=base.replace(b'v3.60.309',b'v3.60.310')
assert H(expected)=='2bbfed09642e5a62271b62f50a27698de9534a6eef1d9696730562fb2a5d5151'
zout=[]
for f,path in ((apk,'assets/www/index.html'),(aab,'base/assets/www/index.html')):
 with zipfile.ZipFile(f) as z:
  assert z.testzip() is None and z.namelist().count(path)==1
  assert z.read(path)==expected
  assert not any(n.endswith('.so') for n in z.namelist())
  if f==aab: assert not any(n.upper().startswith('META-INF/') and n.upper().endswith(('.RSA','.DSA','.EC','.SF')) for n in z.namelist())
 zout.append({'file':f.name,'bytes':f.stat().st_size,'sha256':H(f.read_bytes())})
a=Path('evidence/apk-manifest.txt').read_text()
assert "package: name='com.arenaforgepro.game.v310test' versionCode='310' versionName='3.60.310-test'" in a,a[:250]
assert "minSdkVersion:'24'" in a and "targetSdkVersion:'36'" in a
assert "application-label:'Arena Forge Pro V310 Test'" in a
assert "launchable-activity: name='com.arenaforgepro.game.GameActivity'" in a
ns='{http://schemas.android.com/apk/res/android}'
m=E.parse('evidence/aab-manifest.xml').getroot()
assert m.get('package')=='com.arenaforgepro.game'
assert m.get(ns+'versionCode')=='310' and m.get(ns+'versionName')=='3.60.310'
sdk=m.find('uses-sdk')
assert sdk.get(ns+'targetSdkVersion')=='36' and sdk.get(ns+'minSdkVersion')=='24'
def auth_scheme(node): return [x.get(ns+'scheme') for x in node.findall('.//data') if x.get(ns+'host')=='auth-callback']
assert auth_scheme(m)==['com.arenaforgepro.game']
out={'results':zout,'html_sha256':H(expected),'min_sdk':24,'target_sdk':36,'version_code':310,'apk_app_id':'com.arenaforgepro.game.v310test','aab_app_id':'com.arenaforgepro.game','native_libraries':0,'apk_debug_signature_verified':True,'aab_play_signature_present':False,'physical_device_tested':False,'play_uploaded':False}
print(json.dumps(out,ensure_ascii=False,indent=2))
Path('evidence/verification.json').write_text(json.dumps(out,indent=2)+'\n')
PY
