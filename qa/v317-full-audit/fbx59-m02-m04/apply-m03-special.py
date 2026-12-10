"""Transfer only the archived bow pose phases to exact V317 M01+bulk QA."""
from pathlib import Path
from hashlib import sha256
import sys
base,dest=map(Path,sys.argv[1:]);raw=base.read_bytes()
assert sha256(raw).hexdigest()=='4a4985e618bdc2553c45d2756bb54067e8a066bc392761b9e56062520ae75e63'
old=b'  const P=af285PoseOf(u),r=afM01HitVisual.get(u);'
new=old+b"""
  // M03: V310 KayKit CC0 bow transfer, driven only by the actual special phases.
  // Normal bow, projectile events, renderer effects and combat rules stay as-is.
  if(P&&u.heroType==='af37_orman_okcu'&&u.hp>0&&!u._afBattleGhost&&!env.stun){
    if(P.s===AF285_WIND)env.m03Phase=-1+P.p;
    else if(P.s===AF285_CAST)env.m03Phase=Math.min(.84,P.p*1.34);
  }
"""
assert raw.count(old)==1
candidate=raw.replace(old,new,1)
assert candidate.replace(new,old,1)==raw
with dest.open('xb') as f:f.write(candidate)
print(sha256(candidate).hexdigest())
