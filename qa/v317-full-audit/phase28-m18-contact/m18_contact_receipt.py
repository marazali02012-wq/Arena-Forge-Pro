"""P28 M18: impact contact receipt; exact pinned apply / rollback only."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
import sys
d=Path(sys.argv[1]).read_bytes()
P='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
T='fab461a9bc0f9208149aa5dc30c992d52663f19c9d1b95690c39be9a034ab35a'
assert len(sys.argv)==4 and sys.argv[3] in ('apply','rollback')
forward=sys.argv[3]=='apply'
assert sha256(d).hexdigest()==(P if forward else T)
a=b"""    for(const v of victims){af285Dmg(u,v,u.atk*.4,true,'#d6f3ff');af264Slow(v,1.8,2.5);if(!v.isBarrier)af327Timed(v,'tslow','tslowUntil',v.isBoss?1.08:1.2,2);
      af285LibEmit(u,'fx_ice_slash',v.x,v.lane,.8,3,11,1.45);}"""
b=b"""    for(const v of victims){
      const shield=v.absorbUntil>elapsed?(v.absorb||0):0,tempo=v.tslow,tempoUntil=v.tslowUntil;
      const dealt=af285Dmg(u,v,u.atk*.4,true,'#d6f3ff');
      const chilled=af264Slow(v,1.8,2.5);
      if(!v.isBarrier)af327Timed(v,'tslow','tslowUntil',v.isBoss?1.08:1.2,2);
      if(dealt>0||shield>(v.absorbUntil>elapsed?(v.absorb||0):0)||chilled||
         v.tslow!==tempo||v.tslowUntil!==tempoUntil)
        af285LibEmit(u,'fx_ice_slash',v.x,v.lane,.8,3,11,1.45);
    }"""
if not forward:a,b=b,a
assert d.count(a)==1
c=d.replace(a,b,1)
assert c.replace(b,a,1)==d
assert sha256(c).hexdigest()==(T if forward else P)
with open(sys.argv[2],'xb') as f:f.write(c)
