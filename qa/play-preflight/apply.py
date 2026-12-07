import hashlib
from pathlib import Path
import sys
inp,out=map(Path,sys.argv[1:3])
s=inp.read_bytes()
assert hashlib.sha256(s).hexdigest()=="c4d99ca39e2abb3979a8a85d1dc4c2ce186a33e82a5bfc6511df847e83e504d5"
pairs=[(b"""   const distance = (u.x - st.x) * dir;""",b"""   // A turn towards a target behind the unit is ordinary walking, not a push.
   const facing = (u.facingDir === 1 || u.facingDir === -1) ? u.facingDir : dir;
   const moveDir = u._afCrowdWantsMove && Math.sign(u.x - st.x) === facing ? facing : dir;
   const distance = (u.x - st.x) * moveDir;"""),
(b"""  const ahead=units.filter(other=>other!==u&&other.hp>0&&other.team===u.team&&other.lane===u.lane&&!other.isBarrier&&dir*(other.x-u.x)>0)
    .sort((a,b)=>Math.abs(a.x-u.x)-Math.abs(b.x-u.x));
  const blocker=ahead.find(other=>Math.abs(other.x-u.x)<=Math.max(requiredUnitGap(u,other,u.lane)*1.38,.012));
  const crowdWait=Math.max(0,+u._afCrowdWait||0);""",b"""  const crowdWait=Math.max(0,+u._afCrowdWait||0);
  // The blocker only matters after the crowd timer expires, and never with
  // a reserved melee flank. Keep the original nearest-first tie behavior.
  let blocker;
  if(crowdWait>=.24&&!flankSideValid){
    const ahead=units.filter(other=>other!==u&&other.hp>0&&other.team===u.team&&other.lane===u.lane&&!other.isBarrier&&dir*(other.x-u.x)>0)
      .sort((a,b)=>Math.abs(a.x-u.x)-Math.abs(b.x-u.x));
    blocker=ahead.find(other=>Math.abs(other.x-u.x)<=Math.max(requiredUnitGap(u,other,u.lane)*1.38,.012));
  }""")]
for a,b in pairs:
 assert s.count(a)==1
 s=s.replace(a,b)
out.write_bytes(s)
print(hashlib.sha256(s).hexdigest())
