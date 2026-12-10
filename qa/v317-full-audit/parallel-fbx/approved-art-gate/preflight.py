"""Read-only offline gate for a future single-card supplied art pack. Never installs."""
from pathlib import Path
from hashlib import sha256
from io import BytesIO
from PIL import Image
import json,sys
if not __debug__: sys.exit('The gate requires checks enabled (do not use -O).')
spec,pack,approved=map(Path,sys.argv[1:])
if approved.is_symlink() or approved.resolve().is_relative_to(pack.resolve()):
 sys.exit('Approval receipt must be a trusted separate file, not inside the supplied art pack.')
manifest_path=pack/'manifest.json'
if not manifest_path.is_file() or manifest_path.is_symlink():
 sys.exit('Missing regular manifest.')
d=json.loads(spec.read_bytes()); manifest_bytes=manifest_path.read_bytes()
m=json.loads(manifest_bytes); approval=json.loads(approved.read_bytes())
assert approval['manifestSha256']==sha256(manifest_bytes).hexdigest()
assert approval['sourceHtmlSha256']==d['source']['sha256']==m['sourceHtmlSha256']
c,=[c for c in d['cards'] if c['id']==m['id']==approval['cardId']]
assert m['nativeFacing']==c['facing']
assert m['sourceCredit'] and m['license']
a=c['artistContract']
if c['route']=='AFNewMinions':
 n=a['stockCell'][0]; size={k:(n*4,n*2) for k in a['states']}
else:
 n,h=a['nativeNormalCell']
 size={'bodyAndWeaponTexture':(512,256),'normalAttack':(n*4,h*4)}
assert set(m['entries'])==set(size)
for name,pixels in size.items():
 x=m['entries'][name]; fn=x['file']
 assert isinstance(fn,str) and Path(fn).name==fn and fn not in ('','.','..'),'only local direct child images'
 p=pack/fn; assert p.is_file() and not p.is_symlink()
 if p.stat().st_size>2_000_000:sys.exit('Movement layer exceeds read-only decoding budget.')
 raw=p.read_bytes(); assert sha256(raw).hexdigest()==x['sha256']
 with Image.open(BytesIO(raw)) as im:
  assert im.format in ('PNG','WEBP') and im.size==pixels and 'A' in im.getbands()
  im.load();a0,a1=im.getchannel('A').getextrema(); assert a0==0 and a1>=236
print('Offline package readable and hash-matched for '+m['id']+'. No in-game or visual acceptance.')
