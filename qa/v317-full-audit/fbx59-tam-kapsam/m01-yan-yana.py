#!/usr/bin/env python3
"""Port V310 Quaternius Yan Yana pose keys to V317 QA; no product change."""
from pathlib import Path
import hashlib,json,sys
EXPECTED=sys.argv[3]
p,q=map(Path,sys.argv[1:3]); old=p.read_bytes();assert not q.exists()
assert hashlib.sha256(old).hexdigest()==EXPECTED, 'unreviewed source'
s=old.decode(); mutations=[]
keys=json.dumps(json.loads(Path(__file__).with_name("m01-yan-yana-keys.json").read_text()),separators=(",",":"))
def edit(a,b):
 global s
 assert s.count(a)==1, a
 s=s.replace(a,b,1);mutations.append((a,b))
import re
arm_anchor=re.findall(r'if\(R\.quad[^\n]*?\)K\.restArm=\[0,1\]\.map',s)
assert len(arm_anchor)==1
cond=arm_anchor[0]
edit(cond,cond.replace('if(R.quad','if(R.quad||K.name==="af37_kilicli_asker"',1))
bulk='if(P.bulkGrip)afBulkHands(K,out,i,P.bulkGrip);'
if bulk in s:
 edit(bulk,'if(P.bulkGrip&&!P.m01Grip)afBulkHands(K,out,i,P.bulkGrip);')
else:
 assert 'afBulkHands(K,out,i,P.bulkGrip)' not in s
edit("function solve(K,P,out){", """/* M01 Quaternius CC0 FBX: each wrist is solved on the stock 2D rig. */
const M01_FBX_KEYS="""+keys+""";
function m01Sample(keys,t,angular=-1){
  for(let i=0;i<keys.length-1;i++)if(t>=keys[i][0]&&t<=keys[i+1][0]){
    const a=keys[i],b=keys[i+1],r=(t-a[0])/(b[0]-a[0]),w=r*r*(3-2*r);
    return a.map((v,n)=>n===angular?v+wrap((b[n]-v)*D2R)/D2R*w:lerp(v,b[n],w));
  }
  return null;
}
function m01Keys(shot){return m01Sample(M01_FBX_KEYS[shot.echo?'echo':'lead'],shot.t,3);}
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
edit("  // ================= forward space -> sprite space =================", """  // M01 keeps its existing drawing and feet while both arms take the FBX grip.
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
if "P.bulkGrip=null;" in s:
 edit("if(!env.dead&&!env.stun&&K.restArm&&env.bulkGrip","if(!P.m01Grip&&!env.dead&&!env.stun&&K.restArm&&env.bulkGrip")
edit("  if(hurt>0){dx-=.035*hurt;lean-=8*hurt;head-=10*hurt;arm[0]-=7*hurt;arm[1]-=7*hurt;}","""  // Separate chest/head gestures on actual M01 strikes. No root knockback.
  const m01React=env.m01React&&!env.dead&&!env.stun
    ?m01Sample(M01_FBX_KEYS[env.m01React.clip],env.m01React.t):null;
  P.m01React=m01React?env.m01React.clip:null;
  if(m01React){
    const k=env.m01React.sign;
    lean+=m01React[1]*k;head+=m01React[2]*k;dy+=m01React[3];
    arm[0]+=m01React[4]*k;arm[1]+=m01React[5]*k;
  }else if(hurt>0){dx-=.035*hurt;lean-=8*hurt;head-=10*hurt;arm[0]-=7*hurt;arm[1]-=7*hurt;}""")
edit("function af285PoseEnv(u,env){\n  const P=af285PoseOf(u);","""function af285PoseEnv(u,env){
  const P=af285PoseOf(u),r=afM01HitVisual.get(u);
  if(r&&u.hp>0&&u.lane===r.lane&&!env.stun&&elapsed>=r.t&&elapsed-r.t<=r.life){
    const facing=Math.sign(u.facingDir)||af285Dir(u);
    env.m01React={clip:r.clip,t:(elapsed-r.t)/r.life,sign:r.sign===facing?1:-1};
  }
  if(u.heroType==='af37_kilicli_asker'&&u.hp>0&&!u._afBattleGhost&&!env.stun){
    const c=u._af285C,e=afM01EchoVisual.get(u),lead=afM01LeadVisual.get(u);
    if(P&&c&&!c.done&&elapsed<c.hitAt){
      const timing=P.s===AF285_WIND?-.4355+.24*P.p:Math.max(-.4355,elapsed-c.hitAt);
      if(Number.isFinite(timing))env.m01Ult={t:timing,echo:false};
    }else if(lead&&u.lane===lead.lane&&elapsed>=lead.hit&&elapsed-lead.hit<=.245){
      env.m01Ult={t:elapsed-lead.hit,echo:false};
    }else if(e&&u.lane===e.lane&&elapsed>=e.begin&&elapsed-e.hit<=.245&&
             (e.done||af285Free(u)&&af285ValidTarget(u,e.target,unitAttackRange(u)+.012))){
      env.m01Ult={t:e.done?elapsed-e.hit:Math.min(-.001,elapsed-e.hit),echo:true};
    }
  }""")
edit("AF285_DEFS.af37_kilicli_asker={","""const afM01EchoVisual=new WeakMap(),afM01LeadVisual=new WeakMap(),afM01HitVisual=new WeakMap();
function afM01React(u,t,d,clip){
  if(d>0&&t.hp>0&&!t.isBarrier&&!t._afBattleGhost)
    afM01HitVisual.set(t,{t:elapsed,lane:t.lane,sign:Math.sign(u.x-t.x)||-af285Dir(u),clip,life:clip==='chest'?.30:.34});
}
AF285_DEFS.af37_kilicli_asker={""")
edit("    af285Dmg(u,t,u.atk*.65,true,'#ffcc97');","""    afM01LeadVisual.set(u,{hit:elapsed,lane:u.lane});
    const oldHP=t.hp;af285Dmg(u,t,u.atk*.65,true,'#ffcc97');afM01React(u,t,oldHP-t.hp,'chest');""")
edit("""    af285Later(.10,()=>{
      if(!playing||!units.includes(p)||!af285Free(p)||!af285ValidTarget(p,t,unitAttackRange(p)+.012))return;
      p.attackAnim=.2;
      af285Dmg(p,t,p.atk*.48,true,'#ffdfad');""","""    const visual=p.heroType==='af37_kilicli_asker'&&AF285_LATER.length<48
      ?{begin:elapsed,hit:elapsed+.10,lane:p.lane,target:t,done:false}:null;
    if(visual)afM01EchoVisual.set(p,visual);
    af285Later(.10,()=>{
      if(!playing||!units.includes(p)||!af285Free(p)||!af285ValidTarget(p,t,unitAttackRange(p)+.012)){
        if(visual&&afM01EchoVisual.get(p)===visual)afM01EchoVisual.delete(p);
        return;
      }
      if(visual){visual.hit=elapsed;visual.done=true;}
      p.attackAnim=.2;
      const oldHP=t.hp;af285Dmg(p,t,p.atk*.48,true,'#ffdfad');if(visual)afM01React(p,t,oldHP-t.hp,'head');""")
check=s
for a,b in reversed(mutations):
 assert check.count(b)==1
 check=check.replace(b,a,1)
assert check.encode()==old
q.write_bytes(s.encode())
print(hashlib.sha256(q.read_bytes()).hexdigest())
