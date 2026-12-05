#!/usr/bin/env python3
"""M06: readable airtime and landing with the stock 2D atlas."""
from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:]);old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='e19be9ce1424c980e6a72096c7853b0455e4b7c753e018e75054c9a1cdae031c'
s=old.decode();undo=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);undo.append((b,a))
edit("  flank:{life:.21,kick:.103,lean:.255,down:.013,p:3},","""  flank:{life:.21,kick:.103,lean:.255,down:.013,p:3},
  dive:{life:.32,kick:.081,lean:.198,down:.087,p:4},""")
edit("  else if(special&&id==='af37_orman_okcu')name='frost';","""  else if(special&&id==='afn_bulut_dalgici')name='dive';
  else if(special&&id==='af37_orman_okcu')name='frost';""")
edit("function af285PoseDX(u,px){const P=af285PoseOf(u);return P&&P.pose.dx?P.pose.dx*px*af285Dir(u):0;}","""function af285PoseDX(u,px){
  const P=af285PoseOf(u);
  if(P&&Number.isFinite(P.pose.cloudDrawX))return laneX(P.pose.cloudDrawX)-laneX(u.x);
  return P&&P.pose.dx?P.pose.dx*px*af285Dir(u):0;
}""")
edit("    const x=laneX(u.x),y=(u._afBattleGhost&&Number.isFinite(u._afBattleGhostY)?u._afBattleGhostY:laneY(u.lane,x));",
"""    const x=laneX(u.x)+(u.heroType==='afn_bulut_dalgici'&&u.team==='ally'&&!u._afBattleGhost?af285PoseDX(u,px):0);
    const y=(u._afBattleGhost&&Number.isFinite(u._afBattleGhostY)?u._afBattleGhostY:laneY(u.lane,x));""")
edit("AF285_DEFS.afn_bulut_dalgici={","const afM06Landings=new WeakSet();\nAF285_DEFS.afn_bulut_dalgici={")
edit("""    if(Math.abs(t.x-u.x)>.105)return;
    af285Dmg(u,t,u.atk*1.15,true,'#e0f9ff');""","""    if(Math.abs(t.x-u.x)>.105)return;
    afM06Landings.add(c);
    af285Dmg(u,t,u.atk*1.15,true,'#e0f9ff');""")
edit("""  pose(s,p){
    if(s===AF285_WIND)return {dy:.035*p,tau:-1+.7*p};
    if(s===AF285_CAST)return {dy:-.55*Math.sin(Math.PI*p),tau:.10+.48*p};
    return {dy:.025*(1-p),tau:.58+.42*p};
  }""","""  pose(s,p,u){
    if(s===AF285_WIND)return {state:'attack',frame:p<.5?0:2,dy:0};
    const c=u._af285C;
    if(s===AF285_CAST){
      const target=c?.t;
      const q=Math.max(0,Math.min(1,p));
      const smooth=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x);};
      const lift=q<.38?smooth(q/.38):q<.53?1:1-Math.pow((q-.53)/.47,1.52);
      const lean=q<.43?-.11*Math.sin(Math.PI*q/.43):.27*Math.sin(Math.PI*(q-.43)/.57);
      let cloudDrawX;
      if(target&&af285ValidTarget(u,target,.30)){
        const dir=Math.sign(target.x-u.x)||af285Dir(u);
        const gap=Math.max(.028,(requiredUnitGap(u,target,u.lane)||.028)*.94);
        const end=Math.max(.035,Math.min(.965,u.x+dir*Math.min(.25,Math.max(0,Math.abs(target.x-u.x)-gap))));
        cloudDrawX=u.x+(end-u.x)*smooth((q-.39)/.61);
      }
      // Original tucked stepping tiles contain no strike spray; the strike sheet waits for landing.
      return {state:q<.15?'attack':'walk',frame:q<.15?1:q<.65?3:6,
        dy:-.55*lift,cloudDrawX,ramPose:{air:lift>.04,tilt:lean}};
    }
    if(c&&afM06Landings.has(c))return {state:'attack',frame:p<.27?3:p<.48?4:p<.65?5:p<.83?6:7,dy:0};
    return {state:'idle',frame:0,dy:0};
  }""")
back=s
for b,a in reversed(undo):
 assert back.count(b)==1
 back=back.replace(b,a,1)
assert back.encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
