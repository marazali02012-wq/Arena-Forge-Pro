import hashlib,sys
from pathlib import Path
p,out=map(Path,sys.argv[1:]); raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='556fbd30d24e5ad427c405631aba9fd501e20313dc3f6789dc5d3d63104ed269'
old=r"Portalı yıktın, ilk zaferin! İlk sandığın hazır: SANDIKLAR\'a gir ve aç.".encode()
new=r"Sandığını açmak için SANDIKLAR\'a gir.".encode()
assert raw.count(old)==1 and new not in raw
a=raw.replace(old,new,1);assert a.replace(new,old,1)==raw
with out.open('xb') as f:f.write(a)
print(hashlib.sha256(a).hexdigest())
