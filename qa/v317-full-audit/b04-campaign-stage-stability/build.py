from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]);data=src.read_bytes()
assert hashlib.sha256(data).hexdigest()=='25614b8ae9d16553294659a0afe9825d57248872e567044d8608abcacdcfb327'
assert not dst.exists() and src.resolve()!=dst.resolve()
# level is the next playable stage. highest is updated by the actual victory handler.
old=b'c.highest=Math.max(c.level,Math.min(250,Math.floor(+c.highest||1)));'
new=b'c.highest=Math.max(1,Math.min(250,Math.floor(+c.highest||1)));'
assert data.count(old)==1
out=data.replace(old,new,1)
assert out.count(new)==1 and out.replace(new,old,1)==data
with dst.open('xb') as f:f.write(out)
print(hashlib.sha256(out).hexdigest())
