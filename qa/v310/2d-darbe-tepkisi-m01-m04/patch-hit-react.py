#!/usr/bin/env python3
"""Arena v310: attack-specific hit reactions, visual state only."""
from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:]);data=p.read_bytes()
assert hashlib.sha256(data).hexdigest()=='1a46a3ebf5d888ab135c2abfdaf952b43d3aa916cc4d70862f05676f8b58e85a'
s=data.decode(); undo=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);undo.append((b,a))
edit("function af264CombatEvent(event,unit,other,amount,kind){\n  if(event==='damaged')af287MatchedHit(other,unit,amount,kind);",'''// Visual-only: do not set stun, physical x, HP, cooldown, effects, or network state.
const afRReactions=new WeakMap();
const afRProfiles={
  slash:{life:.23,kick:.086,lean:.23,down:.017,p:2},
  shield:{life:.28,kick:.095,lean:.18,down:.038,p:3},
  frost:{life:.35,kick:.052,lean:.16,down:.033,p:4},
  slam:{life:.37,kick:.137,lean:.29,down:.066,p:5},
  arrow:{life:.19,kick:.062,lean:.124,down:.010,p:1},
  magic:{life:.27,kick:.048,lean:.137,down:.033,p:2}
};
function afRMark(u,source,amount,kind){
  if(!playing||!u||!(u.hp>0)||u.isBarrier||u.isBoss||u._af205Boss||u._afBattleGhost||
     !source||source.team===u.team||!(amount>0)||!Number.isFinite(elapsed))return;
  const special=kind==='af285Physical'||kind==='af285Magic';
  if(!special&&kind!=='hit')return; // poison/burn, old links and pulses are not contact hits
  const id=source.heroType;
  let name='slash';
  if(special&&id==='af37_orman_okcu')name='frost';
  else if(special&&id==='afn_sicrayan_kocbasi')name='slam';
  else if(special&&id==='af37_agir_zirhli')name='shield';
  else if(kind==='af285Magic')name='magic';
  else if(af323IsShooter(source))name='arrow';
  const profile=afRProfiles[name],last=afRReactions.get(u);
  if(last&&elapsed-last.at<.081&&last.profile.p>profile.p)return;
  const direction=Math.abs(u.x-source.x)>.006?Math.sign(u.x-source.x):(source.team==='ally'?1:-1);
  afRReactions.set(u,{name,profile,at:elapsed,direction});
}
function afRVisual(u,px){
  const r=afRReactions.get(u);
  if(!r||u.hp<=0||!Number.isFinite(px)||px<=0)return null;
  const p=(elapsed-r.at)/r.profile.life;
  if(p<0||p>=1)return null;
  const z=p<.20?.37+.63*Math.sin(p/.20*Math.PI*.5):Math.pow((1-p)/.8,r.name==='frost'?1.12:2.05);
  const held=r.name==='frost'&&p>.23?Math.sin((p-.23)*Math.PI*8)*(1-p)*.013:0;
  const active=(u._af285S|0)>0?.72:1;
  return {name:r.name,p,direction:r.direction,x:r.direction*(r.profile.kick*z+held)*px*active,
    lean:r.direction*(r.profile.lean*z+held*.75)*active,compress:r.profile.down*z*active};
}
function af264CombatEvent(event,unit,other,amount,kind){
  if(event==='damaged'&&amount>0)afRMark(unit,other,amount,kind);
  if(event==='damaged')af287MatchedHit(other,unit,amount,kind);''')
edit("ramPose = null) {","ramPose = null, recoil = null) {")
edit("   ctx.translate(x, y0);\n   if(ramPose?.air",'''   ctx.translate(x, y0);
   if(recoil){
     const ground=feet*scale;
     ctx.translate(recoil.x,ground);
     ctx.rotate(recoil.lean*.78);
     ctx.scale(1,1-recoil.compress);
     ctx.translate(0,-ground);
   }
   if(ramPose?.air''')
edit(" function draw(u, ctx, now, x, y, px) {"," function draw(u, ctx, now, x, y, px, recoil=null) {")
edit("   if (ab && geometry[type][ab.state]) { state = ab.state; frame = Math.max(0, Math.min(7, ab.frame | 0)); }",'''   if (ab && geometry[type][ab.state]) { state = ab.state; frame = Math.max(0, Math.min(7, ab.frame | 0)); }
   else if(recoil&&geometry[type].hurt&&recoil.p<.72&&ready(get(type,'hurt'))){
     state='hurt';frame=Math.min(7,Math.floor(recoil.p*10.8));
   }''')
edit("u.facingDir, ab?.ramPose||null);","u.facingDir, ab?.ramPose||null, recoil);")
edit("drawFrame(ctx, type, 'idle', 0, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir) : null);",
     "drawFrame(ctx, type, 'idle', 0, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir,null,recoil) : null);")
edit("  const sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);",
     "  const sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px,afRVisual(u,px));")
edit("  af285PoseEnv(u,env);const M=AF321.pose(","  af285PoseEnv(u,env);env.recoil=afRVisual(u,px);env.recoilFace=fsVis*rig.f;const M=AF321.pose(")
edit("  solve(K,P,st.M);\n  return st.M;",'''  if(env.recoil&&!env.dead){
    const rx=env.recoil,flip=env.recoilFace||1;
    // Visual root shift under planted feet; the world position never changes.
    P.ch+=rx.lean*flip; P.hd-=rx.lean*flip*.25;
    P.rx+=rx.x*.72*flip/Math.max(.03,env.k);
    // Squat only a few sprite pixels; leg IK still uses existing ground targets.
    P.ry+=rx.compress*Hs*.63;
  }
  solve(K,P,st.M);
  return st.M;''')
z=s
for b,a in reversed(undo):
 assert z.count(b)==1,b;z=z.replace(b,a,1)
assert z.encode()==data
q.write_bytes(s.encode())
print(hashlib.sha256(q.read_bytes()).hexdigest())
