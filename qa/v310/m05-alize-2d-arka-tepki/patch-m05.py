#!/usr/bin/env python3
"""Alize: preserve the approved attack and drive pose/recoil from its actual crossing."""
from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:]);old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='73ffd7bd44a72ee3ae0060b693ae302e039ef4c1d8f4469c0afdc0404f988954'
s=old.decode(); undo=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);undo.append((b,a))
edit("  slash:{life:.23,kick:.086,lean:.23,down:.017,p:2},",
"""  slash:{life:.23,kick:.086,lean:.23,down:.017,p:2},
  flank:{life:.21,kick:.103,lean:.255,down:.013,p:3},""")
edit("  if(special&&id==='af37_orman_okcu')name='frost';",
"""  if(special&&id==='afn_alize_bicakli')name='flank';
  else if(special&&id==='af37_orman_okcu')name='frost';""")
edit("u.facingDir, ab?.ramPose||null, recoil);","ab?.facing||u.facingDir, ab?.ramPose||null, recoil);")
edit("""  if(P.pose.state)return {state:P.pose.state,frame:P.pose.frame|0,ramPose:P.pose.ramPose||null};
  if(P.s===AF285_WIND)return {state:'attack',frame:Math.min(2,Math.floor(P.p*3))};
  if(P.s===AF285_CAST)return {state:'attack',frame:3+Math.min(2,Math.floor(P.p*3))};
  return {state:'attack',frame:6+Math.min(1,Math.floor(P.p*2))};""",
"""  if(P.pose.state)return {state:P.pose.state,frame:P.pose.frame|0,ramPose:P.pose.ramPose||null};
  if(P.s===AF285_WIND)return {state:'attack',frame:Math.min(2,Math.floor(P.p*3))};
  // The engine has already moved Alize behind the primary target at this point.
  // Change only the facing of the skill sprite, never u.facingDir or target AI.
  const c=u.heroType==='afn_alize_bicakli'?u._af285C:null;
  const facing=c?.done&&(u._af290RearUntil||0)>elapsed&&c.t===u._af290RearTarget&&c.t?.lane===u.lane&&Math.abs(c.t.x-u.x)>.006
    ? Math.sign(c.t.x-u.x):0;
  if(P.s===AF285_CAST)return {state:'attack',frame:3+Math.min(2,Math.floor(P.p*3)),facing};
  return {state:'attack',frame:6+Math.min(1,Math.floor(P.p*2)),facing};""")
check=s
for b,a in reversed(undo):
 assert check.count(b)==1
 check=check.replace(b,a,1)
assert check.encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
