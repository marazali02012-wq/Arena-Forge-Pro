import hashlib,json,sys,zipfile
from pathlib import Path
d=Path(sys.argv[1]); apk=d/'ArenaForgePro_V313_GERI_DONUS_TEST.apk'; h=hashlib.sha256(apk.read_bytes()).hexdigest()
assert apk.stat().st_size>10_000_000
with zipfile.ZipFile(apk) as archive:
    assert archive.testzip() is None
    assert 'classes.dex' in archive.namelist()
    assert len(archive.namelist())==len(set(archive.namelist()))
    src=archive.read('assets/www/index.html')
    e=hashlib.sha256(src).hexdigest()
    assert e=='c4d99ca39e2abb3979a8a85d1dc4c2ce186a33e82a5bfc6511df847e83e504d5'
    assert b'v3.60.313' in src and b'afMizrakLayers' not in src and b'afFallbackSkin' not in src
b=(d/'badging.txt').read_text()
assert "name='com.arenaforgepro.game.v313test'" in b and "versionCode='313'" in b and "versionName='3.60.313-test'" in b
sig=(d/'signature.txt').read_text()
assert 'Verifies' in sig and 'v2 (APK Signature Scheme v2): true' in sig
(d/'SHA256SUMS').write_text(f'{h}  {apk.name}\n')
(d/'receipt.json').write_text(json.dumps(dict(commit=sys.argv[2],appId='com.arenaforgepro.game.v313test',file=apk.name,size=apk.stat().st_size,sha256=h,htmlSha256=e),indent=2)+'\n')
