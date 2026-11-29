#!/usr/bin/env python3
"""v310-01: protect the portal-line and cleared-lane movement paths."""
from pathlib import Path
import sys
path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1] / 'app/src/main/assets/www/index.html'
changes = [(
 b'''function af305HoldLine(u,dt){
  const line=af305Line(u),d=line-u.x;if(Math.abs(d)<.0008){u.x=line;return;}
  const step=Math.abs(u.speed||.06)*Math.max(0,dt||0)*UNIT_MOVE_PACING;
  u.x+=Math.sign(d)*Math.min(Math.abs(d),Math.max(step,.0008));u.animMove=1;
}''',
 b'''function af305HoldLine(u,dt){
  const line=af305Line(u),d=line-u.x;if(Math.abs(d)<.0008){u.x=af310ClampPortalAdvance(u,line);return;}
  const step=Math.abs(u.speed||.06)*Math.max(0,dt||0)*UNIT_MOVE_PACING;
  const before=u.x;u.x=af310ClampPortalAdvance(u,u.x+Math.sign(d)*Math.min(Math.abs(d),Math.max(step,.0008)));u.animMove=u.x!==before?1:0;
}
// Portal movement is allowed to share friendly slots or exit the lane, but not to cross ordinary enemies.
function af310ClampPortalAdvance(u,next){
  const from=u.x,dir=Math.sign(next-from);
  if(!dir||af264Hidden(u)||af264Buried(u)||afp179IsBuried(u)||u._afp177CaptiveBy)return next;
  for(const other of units){
    if(other===u||other.team===u.team||other.lane!==u.lane||other.hp<=0||other.isBarrier||af264Hidden(other)||af264Buried(other)||afp179IsBuried(other)||other._afp177CaptiveBy)continue;
    if(dir*(other.x-from)<=0)continue;
    const gap=Math.max(0,Math.min(requiredUnitGap(u,other,u.lane),unitAttackRange(u)*.96,unitAttackRange(other)*.96));
    if(!Number.isFinite(gap))throw new Error('v310-01 invalid portal hostile clearance');
    next=dir>0?Math.min(next,other.x-gap):Math.max(next,other.x+gap);
  }
  return dir>0?Math.max(from,next):Math.min(from,next);
}'''),(
 b''' u.x=step>0?Math.max(u.x,nx):Math.min(u.x,nx);
}''',
 b''' u.x=af310ClampPortalAdvance(u,step>0?Math.max(u.x,nx):Math.min(u.x,nx));
}''')]
data=path.read_bytes()
for old,new in changes:
    if data.count(new)==1 and data.count(old)==0: continue
    if data.count(old)!=1 or data.count(new): raise SystemExit('v310-01 unexpected portal movement anchor')
    data=data.replace(old,new,1)
path.write_bytes(data)
print('v310-01 portal movement guard applied')
