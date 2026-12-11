from hashlib import sha256
from pathlib import Path
import sys
P='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
T='143437c77e929d2c7b05215c9080d1f334e669be1b05df17f173fd0c68fa80ef'
old=b"""  const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);"""
new=b"""  const ayaz=f.card==='afn_ayaz_kalkanlisi'&&name==='fx_ice_slash'?afM22BreakOwners.get(f):null;
  if(ayaz&&ayaz.u.hp>0&&ayaz.u.lane===f.lane&&units.includes(ayaz.u)&&Number.isFinite(ayaz.u._vis?.x))ayaz.last=af285Pos(ayaz.u);
  if(ayaz&&!ayaz.last)return;
  const pos=ayaz?ayaz.last:(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c));"""
a=b'AF285_DEFS.afn_ayaz_kalkanlisi={'
b=b'const afM22BreakOwners=new WeakMap();\n'+a
c=b"    af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);"
d=b"""    const f=af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);
    if(f)afM22BreakOwners.set(f,{u,last:Number.isFinite(u._vis?.x)?af285Pos(u):null});"""
base=Path(sys.argv[1]).read_bytes()
back=len(sys.argv)>2 and sys.argv[2]=='--reverse'
assert sha256(base).hexdigest()==(T if back else P)
data=base
pairs=[(old,new),(a,b),(c,d)]
if back:pairs=[(j,i) for i,j in reversed(pairs)]
for i,j in pairs:assert data.count(i)==1;data=data.replace(i,j,1)
for i,j in reversed(pairs):assert data.count(j)==1
if not back:assert sha256(base).hexdigest()==P
else:assert sha256(data).hexdigest()==P
assert sha256(data).hexdigest()==(P if back else T)
sys.stdout.buffer.write(data)
