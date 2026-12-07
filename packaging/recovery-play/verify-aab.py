import hashlib,json,sys,zipfile
from pathlib import Path
from xml.etree import ElementTree
p=Path(sys.argv[1]);a=p/'ArenaForgePro_V313_PLAY_IMZASIZ.aab'
assert a.stat().st_size>10_000_000
n='{http://schemas.android.com/apk/res/android}'
m=ElementTree.parse(p/'manifest.xml').getroot()
assert m.get('package')=='com.arenaforgepro.game'
assert m.get(n+'versionCode')=='313' and m.get(n+'versionName')=='3.60.313'
sdk=m.find('uses-sdk');assert sdk.get(n+'minSdkVersion')=='24' and sdk.get(n+'targetSdkVersion')=='36'
with zipfile.ZipFile(a) as z:
    assert z.testzip() is None
    names=z.namelist()
    assert len(set(names))==len(names)
    assert all(k in names for k in ('base/manifest/AndroidManifest.xml','base/dex/classes.dex','base/resources.pb','BundleConfig.pb'))
    assert not any(x.upper().startswith('META-INF/') and x.upper().endswith(('.SF','.RSA','.EC','.DSA')) for x in names),'AAB must be unsigned'
    e=hashlib.sha256(z.read('base/assets/www/index.html')).hexdigest()
    assert e=='c4d99ca39e2abb3979a8a85d1dc4c2ce186a33e82a5bfc6511df847e83e504d5'
h=hashlib.sha256(a.read_bytes()).hexdigest()
(p/'SHA256SUMS').write_text(f'{h}  {a.name}\n')
(p/'receipt.json').write_text(json.dumps(dict(commit=sys.argv[2],appId=m.get('package'),versionName=m.get(n+'versionName'),file=a.name,size=a.stat().st_size,sha256=h,htmlSha256=e,signed=False),indent=2)+'\n')
