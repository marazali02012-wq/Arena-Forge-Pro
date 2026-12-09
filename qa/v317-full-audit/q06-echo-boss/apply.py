from pathlib import Path
from hashlib import sha256
import sys
a=Path(sys.argv[1]).read_bytes()
assert sha256(a).hexdigest()=='b1c3643ca5db1d6d1568c8e49a3f48ea0e1c28f322098d2e02b8fc568509aeee'
edits=[
(b"const px=af320BodyPx(R,u.lane)*(u._af205Boss?1.32:1),x=",
 b"const px=af320BodyPx(R,u.lane)*(u._af205Boss?(gameMode==='echo'?1.60:1.32):1),x="),
(b"const big=(u.isBoss||u._af205Boss||u._afp263Boss)?1.12:1,w=px*1.05*big,",
 b"const big=u._af205Boss&&gameMode==='echo'?1.28:(u.isBoss||u._af205Boss||u._afp263Boss)?1.12:1,w=px*1.05*big,"),
(b"if(!af317QuietMinion(u)&&isHeroUnit&&(!af382HudDense||u.isCommander||u.isBoss)&&(u.showLabelUntil||0)>elapsed){",
 b"if(!u._af205Boss&&!af317QuietMinion(u)&&isHeroUnit&&(!af382HudDense||u.isCommander||u.isBoss)&&(u.showLabelUntil||0)>elapsed){"),
]
b=a
for p,q in edits:
 assert b.count(p)==1
 b=b.replace(p,q)
inv=b
for p,q in reversed(edits):
 assert inv.count(q)==1
 inv=inv.replace(q,p)
assert inv==a
Path(sys.argv[2]).write_bytes(b)
print(sha256(b).hexdigest())
