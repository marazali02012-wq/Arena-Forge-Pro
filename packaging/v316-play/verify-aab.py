import hashlib,json,sys,zipfile
from pathlib import Path
from xml.etree import ElementTree
p=Path(sys.argv[1]);a=p/'ArenaForgePro_V316_PLAY_IMZASIZ.aab'
assert a.stat().st_size>10_000_000
n='{http://schemas.android.com/apk/res/android}'
m=ElementTree.parse(p/'manifest.xml').getroot()
assert m.get('package')=='com.arenaforgepro.game'
assert m.get(n+'versionCode')=='316' and m.get(n+'versionName')=='3.60.316'
sdk=m.find('uses-sdk');assert sdk.get(n+'minSdkVersion')=='24' and sdk.get(n+'targetSdkVersion')=='36'
with zipfile.ZipFile(a) as z:
    assert z.testzip() is None
    names=z.namelist()
    assert len(set(names))==len(names)
    assert all(k in names for k in ('base/manifest/AndroidManifest.xml','base/dex/classes.dex','base/resources.pb','BundleConfig.pb'))
    assert not any(x.upper().startswith('META-INF/') and x.upper().endswith(('.SF','.RSA','.EC','.DSA')) for x in names),'AAB must be unsigned'
    html=z.read('base/assets/www/index.html')
    assert b'window.afNativeBattleQA=' not in html
    e=hashlib.sha256(html).hexdigest()
    assert e==sys.argv[3]
h=hashlib.sha256(a.read_bytes()).hexdigest()
(p/'SHA256SUMS').write_text(f'{h}  {a.name}\n')
(p/'receipt.json').write_text(json.dumps(dict(commit=sys.argv[2],appId=m.get('package'),versionCode=int(m.get(n+'versionCode')),versionName=m.get(n+'versionName'),file=a.name,size=a.stat().st_size,sha256=h,htmlSha256=e,signed=False,testedV315CandidateHtmlSha256='bfaeab199720093951932e12c0770b1511f1f6cc5a1a436e05fede4dc679d1ed',nineModeRun=47936166396,androidVisualRun=47936403311),indent=2)+'\n')
