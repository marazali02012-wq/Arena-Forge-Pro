"""V316 exact source -> isolated B02 timer candidate. No live deployment."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3])
assert src.resolve()!=dst.resolve() and not dst.exists(), 'Refusing overwrite'
a=src.read_bytes()
assert hashlib.sha256(a).hexdigest()=='28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687', 'Wrong base'
changes=[(b'const k=ctx();if(k&&!k.resultApplied)status(',b'const k=ctx();if(k===c&&c.active&&!c.resultApplied)status('),(b'c.verifyTimer=setTimeout(()=>{\n  if(c.confirmedOutcome)',b'c.verifyTimer=setTimeout(()=>{\n  if(ctx()!==c||!c.active||c.resultApplied)return;\n  if(c.confirmedOutcome)')]
b=a
for old,new in changes:
 assert b.count(old)==1
 b=b.replace(old,new,1)
r=b
for old,new in reversed(changes):
 assert r.count(new)==1
 r=r.replace(new,old,1)
assert r==a
dst.write_bytes(b)
print(hashlib.sha256(b).hexdigest())
