from pathlib import Path
from hashlib import sha256
import sys
p=Path(sys.argv[1]).read_bytes()
assert sha256(p).hexdigest()=='488f27a7c6956699b9785b4e1b90e04a7076f62c101736207859954965336602'
fx=Path(__file__).with_name('lightning.js').read_bytes()
one=b"function af36BossSpecialAttackTick(){"
spawn=b" if(AF263_NEW_BOSSES[bossArt.key])bossUnit._afp263Boss=bossArt.key;"
hit=b"hit.forEach((u,i)=>{af327DealDamage(u,atk*(phase===2?.88:.72),{team:'enemy',color:'#6dc8ff',kind:'boss_lightning',key:'F\xc4\xb1rt\xc4\xb1na Ejderi'});"
draw=b"function af285Draw(){\n  af310AbilityPillRects=null;"
pairs=[
 (one,fx+one),
 (spawn,b" if(af317LightningOn(bossUnit))af285FxImg('fx_storm_bind');\n"+spawn),
 (hit,hit.replace(b"=>{af327DealDamage",b"=>{const dealt=af327DealDamage")+b"af317LightningMark(boss,u,dealt);"),
 (draw,draw.replace(b"  af310AbilityPillRects",b"  af317LightningDraw();\n  af310AbilityPillRects")),
]
v=p
for a,b in pairs:
 assert v.count(a)==1,a
 v=v.replace(a,b,1)
undo=v
for a,b in reversed(pairs):
 assert undo.count(b)==1,b
 undo=undo.replace(b,a,1)
assert undo==p
Path(sys.argv[2]).write_bytes(v)
print(sha256(v).hexdigest())
