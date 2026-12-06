from pathlib import Path
from hashlib import sha256
from base64 import b64encode
import sys
src,out=map(Path,sys.argv[1:]);root=Path(__file__).parent;base=src.read_bytes()
assert src.resolve()!=out.resolve()
assert sha256(base).hexdigest()=='43c317a27ca64b13b338fef27aa28cf84b23ea1cbdc0384fdaedfd11f4e0fe0c'
a=b'function af327DrawFx(){\n const s=af327S;'
old=b'const d=u.dots[k];if(d.until<=now)continue;const col=/poison|venom/.test(k)'
new=b"""const d=u.dots[k];if(d.until<=now)continue;if((k==='burn'&&afV310Cinder(u,v,now,d))||(k==='poison'&&afV310M46OwnPoison(u,d))){i++;continue;}const col=/poison|venom/.test(k)"""
js=(root/'cinder.js').read_bytes().replace(b'__CINDER_ATLAS__',b64encode((root/'cinder.webp').read_bytes()))
assert base.count(a)==base.count(old)==1
final=base.replace(a,js+a).replace(old,new)
assert final.replace(js+a,a).replace(new,old)==base
out.write_bytes(final)
print(sha256(final).hexdigest())
