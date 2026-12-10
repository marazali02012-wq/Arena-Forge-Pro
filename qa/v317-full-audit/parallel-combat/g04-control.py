from hashlib import sha256
from pathlib import Path
import sys
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes()
assert sha256(raw).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
pairs=[(b'hurt=(env.softMinionHurt?.10:.36)',b'hurt=(env.softMinionHurt?.18:.36)'),(b'(env.softMinionHurt?.043:.116)',b'(env.softMinionHurt?.068:.116)')]
out=raw
for a,b in pairs:
 assert out.count(a)==1
 out=out.replace(a,b)
assert sha256(out).hexdigest()=='1963aa8e6e039fa7e9086b60614e4dcf0ee02f250e29ef9853e8ef206c9469f4'
with dst.open('xb') as f:f.write(out)
