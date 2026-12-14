"""Dry R4 HUD alignment candidate. Never apply to a different source hash."""
import hashlib,sys
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
BASE='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
old=b'window.__afp263HudFloor(x,barW)'
new=b'window.__afp263HudFloor(af303HudX.has(u)?af303HudX.get(u):x,barW)'
b=Path(sys.argv[1]).read_bytes();assert H(b)==BASE
i=b.index(b'function af320DrawHud(u){'); j=b.index(b'\n}',i)+2
f=b[i:j]
assert f.count(old)==1 and new not in f
out=b[:i]+f.replace(old,new,1)+b[j:]
assert out.count(new)==1 and H(out.replace(new,old,1))==BASE
with Path(sys.argv[2]).open('xb') as f:f.write(out)
print(H(out))
