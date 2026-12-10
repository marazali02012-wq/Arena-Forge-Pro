from hashlib import sha256
from pathlib import Path
import sys
source,target=map(Path,sys.argv[1:3])
v=source.read_bytes()
assert sha256(v).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
a=b"  if(p<.35){ctx.globalAlpha=(.35-p)*2.6;af327Glow(c.x,c.y-px*.55,px*.6,'#ffd85e',1);}"
b=b"  if(p<.35)af327Glow(c.x,c.y-px*.55,px*.6,'#ffd85e',.43*(1-p/.35)); // alpha belongs to the glow helper; preserve the shielded body"
assert v.count(a)==1 and v.count(b)==0
o=v.replace(a,b,1)
assert o.count(b)==1 and o.replace(b,a,1)==v
with target.open('xb') as f:f.write(o)
print(sha256(o).hexdigest())
