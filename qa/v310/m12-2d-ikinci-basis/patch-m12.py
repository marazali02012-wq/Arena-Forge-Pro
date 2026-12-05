#!/usr/bin/env python3
"""M12: two visual thrusts aligned to the two real damage events."""
from pathlib import Path
import hashlib,sys
source,out=map(Path,sys.argv[1:]);old=source.read_bytes()
assert hashlib.sha256(old).hexdigest()=='220129d2e1cd08e427749b7386a0aef63fc8858099b57f010aaff1fe8435caa5'
s=old.decode(); undo=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);undo.append((b,a))
edit("  staffCounter:{life:.29,kick:.076,lean:.27,down:.047,p:4},","""  staffCounter:{life:.29,kick:.076,lean:.27,down:.047,p:4},
  spearFirst:{life:.16,kick:.049,lean:.143,down:.018,p:3},
  spearSecond:{life:.28,kick:.101,lean:.247,down:.047,p:5},""")
edit("  else if(special&&id==='af37_dovus_ustasi')name='staffCounter';","""  else if(special&&id==='af37_dovus_ustasi')name='staffCounter';
  else if(special&&id==='af37_dovus_ustasi_ii')name=afM12Contact.get(source)?.second===elapsed?'spearSecond':'spearFirst';""")
edit("const STYLE={\n m11Staff:", """const STYLE={
 m12Spear:{W:.38,R:.24,keys:[
    [-1,0,0,0,0,0,0,N,0,0,0],
    [-.57,-.032,.018,-3,-2,-7,22,-34,13,19,0],
    [-.12,-.043,.022,-2,-1,-4,31,-10,16,19,0],
    [0,.072,.016,9,-1,23,-7,1,13,7,0],
    [.20,.061,.022,8,1,18,5,5,14,11,0],
    [.48,-.025,.019,-2,0,-6,28,0,12,14,0],
    [1,0,0,0,0,0,0,N,0,0,0]]},
 m11Staff:""")
edit("  const S=env.m11Staff?STYLE.m11Staff:", "  const S=env.m12Spear?STYLE.m12Spear:env.m11Staff?STYLE.m11Staff:")
edit("    if(P.m11Axis?.side===i)ax=P.m11Axis.axis;","""    if(P.m11Axis?.side===i)ax=P.m11Axis.axis;
    if(P.m12Axis?.side===i)ax=P.m12Axis.axis;""")
edit("  if(wA>.001&&tau!==null){\n    const [a,b,u]=interpKeys(S.keys,tau);","""  const m12=env.m12Spear&&K.name==='af37_dovus_ustasi_ii'&&!env.dead&&R.w
    ? R.w.find(item=>item.h===R.wh&&item.t==='spear'&&item.p.length>1):null;
  P.m12Axis=null;
  if(m12){
    const g=R['h'+R.wh],z=m12.p.at(-1),x=z[0]-g[0],y=z[1]-g[1],len=Math.hypot(x,y);
    if(len>0)P.m12Axis={side:W_,axis:[x/len,y/len],phi:Math.atan2(y,x*f)/D2R};
  }
  if(wA>.001&&tau!==null){
    const [a,b,u]=interpKeys(S.keys,tau);""")
edit("    const phi0=P.m11Axis?P.m11Axis.phi:", "    const phi0=P.m12Axis?P.m12Axis.phi:P.m11Axis?P.m11Axis.phi:")
edit("    thr+=L_(10)*wA;", """    thr+=L_(10)*wA;
    if(m12&&env.m12Second){
      const secondWeight=1-sstep(0,.52,tau);
      dx+=.032*secondWeight;lean+=4*secondWeight;dy+=.008*secondWeight;
    }""")
edit("  env.m11Staff=P.pose.m11Staff===true;","""  env.m11Staff=P.pose.m11Staff===true;
  env.m12Spear=P.pose.m12Spear===true;
  env.m12Second=P.pose.m12Second===true;""")
edit("AF285_DEFS.af37_dovus_ustasi_ii={","""const afM12Contact=new WeakMap();
AF285_DEFS.af37_dovus_ustasi_ii={""")
edit("    af285Dmg(u,t,u.atk*.75,true,'#f4e0c0');","""    const strokes={c,first:elapsed,second:null};
    afM12Contact.set(u,strokes);
    af285Dmg(u,t,u.atk*.75,true,'#f4e0c0');""")
edit("      af285Dmg(u,second,u.atk*.65,true,'#ffe9c7');","""      strokes.second=elapsed;
      af285Dmg(u,second,u.atk*.65,true,'#ffe9c7');""")
edit("""  pose(s,p){
    if(s===AF285_WIND)return {dx:-.04*af285Ease(p),dy:.015*p,tau:-1+.95*p};
    if(s===AF285_CAST)return {dx:-.04+.13*p,dy:.015,tau:p*.45};
    return {dx:.09*(1-p),dy:.015*(1-p),tau:.45+.55*p};
  },
  vis:{wind:'spear_draw',cast:null,rec:null}""","""  pose(s,p,u){
    if(u._afBattleGhost)return null;
    if(s===AF285_WIND)return {m12Spear:true,tau:-1+.88*af285Ease(p)};
    if(s===AF285_CAST)return {m12Spear:true,tau:-.12+.06*af285Ease(p)};
    const v=afM12Contact.get(u);
    if(!v||v.c!==u._af285C)return {tau:null};
    if(v.second!==null)return {m12Spear:true,m12Second:true,tau:Math.min(1,(elapsed-v.second)/.115)};
    // Withdraw after the first strike. Do not advance again unless the second callback landed.
    const t=elapsed-v.first;
    return {m12Spear:true,tau:t<.088?Math.min(.48,t/.088*.48):.48+Math.min(1,(t-.088)/.18)*.52};
  },
  vis:{wind:'spear_draw',cast:null,rec:null}""")
z=s
for b,a in reversed(undo):
 assert z.count(b)==1,b
 z=z.replace(b,a,1)
assert z.encode()==old
out.write_bytes(s.encode())
print(hashlib.sha256(out.read_bytes()).hexdigest())
