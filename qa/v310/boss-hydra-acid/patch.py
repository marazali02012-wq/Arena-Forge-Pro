from base64 import b64encode
from hashlib import sha256
from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:]); root=Path(__file__).parent; b=src.read_bytes()
assert src.resolve()!=out.resolve() and not out.exists()
assert sha256(b).hexdigest()=='6b8d8d7bdca62511a3fb15836adcc51d9868a2f1e804d1eabbc7fbd5fed3a5e2'
js=(root/'acid.js').read_bytes().replace(b'__ACID_ATLAS__',b64encode((root/'acid.webp').read_bytes()))
anchor=b'function af327DrawFx(){\n const s=af327S;'
old=b"if(d>0)af327AddDot(u,Math.max(1,atk*(phase===2?.26:.20)),3.6,'poison','enemy');"
new=b"if(d>0){const oldDose=u.dots?.poison;af327AddDot(u,Math.max(1,atk*(phase===2?.26:.20)),3.6,'poison','enemy');const newDose=u.dots?.poison;if(newDose&&newDose!==oldDose)afV310HydraDose.add(newDose);}"
draw=b"(k==='poison'&&afV310M46OwnPoison(u,d))"
after=b"(k==='poison'&&(afV310M46OwnPoison(u,d)||afV310HydraDraw(u,v,now,d)))"
parts=[(anchor,js+anchor),(old,new),(draw,after)]
for a,z in parts:
 assert b.count(a)==1
 b=b.replace(a,z)
check=b
for a,z in reversed(parts):
 assert check.count(z)==1
 check=check.replace(z,a)
assert check==src.read_bytes()
out.write_bytes(b); print(sha256(b).hexdigest())
