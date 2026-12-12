"""Private staging and unsigned bundle integrity. A candidate code is not proof of Play availability."""
from pathlib import Path
from hashlib import sha256
import sys, zipfile, subprocess, xml.etree.ElementTree as ET
source, project, code, *verify = sys.argv[1:]
root=Path(project)
assert code.isdecimal() and 316<int(code)<=2100000000
raw=Path(source).read_bytes()
assert sha256(raw).hexdigest()=='3bfe19833296499819f5057551fcde50c48cc0dfc334bfd8da416dd43ebb16ea'
for marker in (b'<meta name="afp-build" content="v3.60.316" />',b'<title>Arena Forge Pro v3.60.316</title>'):
    assert raw.count(marker)==1
    raw=raw.replace(marker,marker.replace(b'316',code.encode()))
asset=root/'app/src/main/assets/www/index.html'
version=root/'version.properties'
if not verify:
    assert not asset.exists(), 'Use an empty private asset stage'
    asset.parent.mkdir(parents=True,exist_ok=True)
    asset.write_bytes(raw)
    version.write_text(f'versionCode={code}\n')
else:
    jar,bundle=verify
    assert asset.read_bytes()==raw and version.read_text().strip()==f'versionCode={code}'
    tool=['java','-jar',jar]
    subprocess.run(tool+['validate','--bundle='+bundle],check=True,stdout=subprocess.DEVNULL)
    manifest=ET.fromstring(subprocess.check_output(tool+['dump','manifest','--bundle='+bundle]))
    ns='{http://schemas.android.com/apk/res/android}'
    assert manifest.get('package')=='com.arenaforgepro.game'
    assert manifest.get(ns+'versionCode')==code and manifest.get(ns+'versionName')=='3.60.'+code
    assert manifest.get(ns+'compileSdkVersion')=='36'
    sdk=manifest.find('uses-sdk')
    assert sdk.get(ns+'minSdkVersion')=='24' and sdk.get(ns+'targetSdkVersion')=='36'
    with zipfile.ZipFile(bundle) as z:
        assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())
        assert not any(n.upper().startswith('META-INF/') and n.upper().endswith(('.RSA','.DSA','.EC','.SF')) for n in z.namelist())
        assert z.read('base/assets/www/index.html')==raw
        assert z.read('base/assets/launch/war-arena.webp')==(root/'app/src/main/assets/launch/war-arena.webp').read_bytes()
    print('unsigned',sha256(Path(bundle).read_bytes()).hexdigest())
print('HTML',sha256(raw).hexdigest())
