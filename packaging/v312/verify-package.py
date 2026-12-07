import hashlib, json, sys, zipfile
from pathlib import Path
from xml.etree import ElementTree
root=Path(sys.argv[1])
engine='b6c10399108c9b2a208b161b8c689df6f2e5d0ee5a2bd573108a6e3992c28b2e'
ns='{http://schemas.android.com/apk/res/android}'
manifest=ElementTree.parse(root/'aab-manifest.xml').getroot()
assert manifest.get('package')=='com.arenaforgepro.game'
assert manifest.get(ns+'versionCode')=='312'
assert manifest.get(ns+'versionName')=='3.60.312'
sdk=manifest.find('uses-sdk')
assert sdk.get(ns+'minSdkVersion')=='24' and sdk.get(ns+'targetSdkVersion')=='36'
def verify(path,key,aab):
    data=path.read_bytes()
    assert len(data)>10_000_000
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(set(z.namelist()))
        for suffix in ['manifest/AndroidManifest.xml','dex/classes.dex','resources.pb']:
            if aab: assert 'base/'+suffix in z.namelist(),suffix
        if aab:
            assert not any(n.upper().startswith('META-INF/') and n.upper().endswith(('.RSA','.DSA','.EC','.SF')) for n in z.namelist()),'unsigned AAB only'
        assert hashlib.sha256(z.read(key)).hexdigest()==engine
    return dict(name=path.name,size=len(data),sha256=hashlib.sha256(data).hexdigest(),embeddedHtmlSHA256=engine)
a=verify(root/'ArenaForgePro_V312_IMZASIZ.aab','base/assets/www/index.html',True)
b=verify(root/'ArenaForgePro_V312_TEST.apk','assets/www/index.html',False)
file=(root/'apk-badging.txt').read_text()
assert "name='com.arenaforgepro.game.v312test'" in file and "versionCode='312'" in file
(root/'files.json').write_text(json.dumps({'release':a,'test':b,'commit':sys.argv[2]},indent=2)+'\n')
(root/'SHA256SUMS').write_text(''.join(f"{e['sha256']}  {e['name']}\n" for e in (a,b)))
