#!/usr/bin/env python3
"""Isolated M01 Yan Yana visual candidate. No game balance or asset change."""
from pathlib import Path
import hashlib,sys
EXPECTED='a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf'
p,q=map(Path,sys.argv[1:]); old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()==EXPECTED, 'unreviewed source'
s=old.decode(); mutations=[]
def edit(a,b):
 global s
 assert s.count(a)==1, a
 s=s.replace(a,b,1);mutations.append((a,b))
edit('if(R.quad)K.restArm=[0,1].map','if(R.quad||K.name==="af37_kilicli_asker")K.restArm=[0,1].map')
edit("function solve(K,P,out){", """/* M01 visual-only action curves. Coordinates refer to the existing 256px sprite.
 * Each grip is solved separately from the same blade axis; neither hand translates the mesh root. */
const m01SlashKeys=[
  // seconds from registered hit, sword-hand x/y, blade angle, crouch, lean, pose influence
  [-.436,112,137,-24, 0, 0,0],
  [-.334,128,128,-61, 6,-6,.72],
  [-.226,125,113,-102, 7,-8,1],
  [-.110,129,103,-117, 5,-7,1],
  [-.043,139,109,-93, 6,-2,1],
  [0,151,123,-17, 8,8,1],
  [.067,151,131,45, 8,10,1],
  [.140,142,134,66, 5,6,.82],
  [.245,122,139,46, 0,0,0]
];
const m01EchoKeys=[
  [-.104,125,120,-63, 3,-1,0],
  [-.055,132,107,-116, 6,-5,1],
  [0,150,122,-15, 7,7,1],
  [.074,148,131,46, 7,8,1],
  [.149,141,134,67, 4,5,.7],
  [.235,120,136,50, 0,0,0]
];
function m01Keys(shot){
  const keys=shot.echo?m01EchoKeys:m01SlashKeys,t=shot.t;
  for(let i=0;i<keys.length-1;i++)if(t>=keys[i][0]&&t<=keys[i+1][0]){
    const a=keys[i],b=keys[i+1],r=(t-a[0])/(b[0]-a[0]),w=r*r*(3-2*r);
    return a.map((v,n)=>lerp(v,b[n],w));
  }
  return null;
}
function m01BladeAxis(R){
  const h=R.hL,a=R.w[0].p.at(-1);
  return [a[0]-h[0],a[1]-h[1]];
}
function m01Grip(K,P,M,i,pose){
  const R=K.rig,S=i?'R':'L',a=pose[3]*D2R;
  const q=[pose[1]-(i?10*Math.cos(a):0),pose[2]-(i?10*Math.sin(a):0)];
  const rest=apply(M,FA[i]*6,R['h'+S][0],R['h'+S][1]);
  const influence=pose[6];
  const T=[lerp(rest[0],q[0],influence),lerp(rest[1],q[1],influence)];
  const ik=armIK(K,M,i,T);
  mulRot(M,UA[i]*6,M,CHEST*6,R['s'+S][0],R['s'+S][1],ik[0]);
  mulRot(M,FA[i]*6,M,UA[i]*6,R['e'+S][0],R['e'+S][1],ik[1]);
}
function solve(K,P,out){""")
edit("    let th=P.wp[i];","""    if(P.m01Grip)m01Grip(K,P,out,i,P.m01Grip);
    let th=P.wp[i];""")
edit("    const ax=K.itemAxis[i];","    const ax=P.m01Grip&&i===0?m01BladeAxis(R):K.itemAxis[i];")
edit("  // ================= forward space -> sprite space =================", """  // M01 keeps its existing drawing and feet while both arms take the authored grip.
  const m01=K.name==='af37_kilicli_asker'&&K.restArm&&!env.dead&&!env.stun&&env.m01Ult?m01Keys(env.m01Ult):null;
  P.m01Grip=m01&&m01[6]>.001?m01:null;
  if(P.m01Grip){
    const w=m01[6];dy=lerp(dy,m01[4]/Hs,w);lean=lerp(lean,m01[5],w);
    head=lerp(head,-m01[5]*.28,w);dx=lerp(dx,0,w);thr=0;
    const blade=m01BladeAxis(R);
    const base=Number.isFinite(phiW)?phiW:Math.atan2(blade[1],blade[0])*180/Math.PI+lean-arm[W_]-elb[W_];
    phiW=base+wrap((m01[3]-base)*D2R)/D2R*w;
  }
  // ================= forward space -> sprite space =================""")
edit("function af285PoseEnv(u,env){\n  const P=af285PoseOf(u);","""function af285PoseEnv(u,env){
  const P=af285PoseOf(u);
  if(u.heroType==='af37_kilicli_asker'&&u.hp>0&&!u._afBattleGhost&&!env.stun){
    const c=u._af285C;
    if(P&&c){
      const timing=P.s===AF285_WIND?-.4355+P.p*.24:elapsed-c.hitAt;
      if(Number.isFinite(timing))env.m01Ult={t:timing,echo:false};
    }else{
      const e=afM01EchoVisual.get(u);
      if(e&&elapsed<=e.hit+.235)env.m01Ult={t:elapsed-e.hit,echo:true};
    }
  }""")
edit("AF285_DEFS.af37_kilicli_asker={","const afM01EchoVisual=new WeakMap();\nAF285_DEFS.af37_kilicli_asker={")
edit("""    af285Later(.10,()=>{
      if(!playing||!units.includes(p)||!af285Free(p)||!af285ValidTarget(p,t,unitAttackRange(p)+.012))return;
      p.attackAnim=.2;
      af285Dmg(p,t,p.atk*.48,true,'#ffdfad');""","""    const visual=p.heroType==='af37_kilicli_asker'&&AF285_LATER.length<48?{hit:elapsed+.10}:null;
    if(visual)afM01EchoVisual.set(p,visual);
    af285Later(.10,()=>{
      if(!playing||!units.includes(p)||!af285Free(p)||!af285ValidTarget(p,t,unitAttackRange(p)+.012)){
        if(visual&&afM01EchoVisual.get(p)===visual)afM01EchoVisual.delete(p);
        return;
      }
      if(visual)visual.hit=elapsed; // actual second strike tick, not estimated render time
      p.attackAnim=.2;
      af285Dmg(p,t,p.atk*.48,true,'#ffdfad');""")
check=s
for a,b in reversed(mutations):
 assert check.count(b)==1
 check=check.replace(b,a,1)
assert check.encode()==old
q.write_bytes(s.encode())
print(hashlib.sha256(q.read_bytes()).hexdigest())
