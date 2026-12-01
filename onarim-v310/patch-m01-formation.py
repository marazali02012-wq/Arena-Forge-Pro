#!/usr/bin/env python3
"""M01: stable two-member visual depth; no gameplay coordinates or rules changed."""
from pathlib import Path
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'app/src/main/assets/www/index.html'
s=p.read_bytes()
if b'function af310M01FormationDY(' in s:
    print('M01 depth already applied');sys.exit(0)
def replace(a,b,n=1):
    global s
    if s.count(a)!=n:raise SystemExit('M01 depth anchor mismatch: '+str(a[:160])+' count='+str(s.count(a)))
    s=s.replace(a,b)
replace(b'function af34034MeleeFlankOffset(u,px){',b'''// M01 paired infantry has stable, opposing depth slots. The generic melee flank
// offset can cancel those slots and merge both silhouettes during a paired strike.
function af310M01FormationDY(u,px){
  if(!u||u.heroType!=='af37_kilicli_asker'||!u._af214GroupMember||!u._afSkeletonCloneSide)return null;
  const g=Math.abs(laneY(1,W*.5)-laneY(0,W*.5))||H*.18;
  // Widen only the render depth by 25%; feet stay in their own lane.
  return Math.sign(u._afSkeletonCloneSide)*Math.min(px*.30,g*.20);
}
function af34034MeleeFlankOffset(u,px){''')
replace(b'af304LaneDY((u._afSkeletonCloneSide||0)*px*.15+af34034MeleeFlankOffset(u,px))',b'(af310M01FormationDY(u,px)??af304LaneDY((u._afSkeletonCloneSide||0)*px*.15+af34034MeleeFlankOffset(u,px)))',2)
replace(b'const x=laneX(u.x),y=(u._afBattleGhost&&Number.isFinite(u._afBattleGhostY)?u._afBattleGhostY:laneY(u.lane,x));',b'const x=laneX(u.x),y=(u._afBattleGhost&&Number.isFinite(u._afBattleGhostY)?u._afBattleGhostY:laneY(u.lane,x))+(af310M01FormationDY(u,px)??0);')
replace(b'af304LaneDY(u._af214GroupMember?u._afSkeletonCloneSide*px*.15:0)',b'(af310M01FormationDY(u,px)??af304LaneDY(u._af214GroupMember?u._afSkeletonCloneSide*px*.15:0))')
replace(b'af304LaneDY(u?._af214GroupMember?u._afSkeletonCloneSide*px*.15:0)',b'(af310M01FormationDY(u,px)??af304LaneDY(u?._af214GroupMember?u._afSkeletonCloneSide*px*.15:0))')
replace(b'life:afpFallLife,max:afpFallLife,colossusBoss:',b'life:afpFallLife,max:afpFallLife,_af310M01Depth:af310M01FormationDY(u,af320BodyPx(af320Resolve(u),u.lane))||0,colossusBoss:')
replace(b't=1-a,x=laneX(f.x),y=laneY(f.lane,x)+1,r=f.ref;',b't=1-a,x=laneX(f.x),y=laneY(f.lane,x)+1+(f._af310M01Depth||0),r=f.ref;')
p.write_bytes(s)
print('M01 formation depth: live, legacy, ghost, marker, shadow, fallen aligned')
