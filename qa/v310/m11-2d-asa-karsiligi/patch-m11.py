#!/usr/bin/env python3
"""M11: readable 2D staff guard and on-contact counter."""
from pathlib import Path
import hashlib,sys
source,out=map(Path,sys.argv[1:]);old=source.read_bytes()
assert hashlib.sha256(old).hexdigest()=='36440ab1930e116599e5abb0a4107b773594e016c9ce3c36c09151918eda6c04'
s=old.decode(); undo=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);undo.append((b,a))
edit("  duelPoint:{life:.21,kick:.091,lean:.205,down:.019,p:3},","""  duelPoint:{life:.21,kick:.091,lean:.205,down:.019,p:3},
  staffCounter:{life:.29,kick:.076,lean:.27,down:.047,p:4},""")
edit("  else if(special&&id==='af37_cuce_savasci')name='hammerDrop';","""  else if(special&&id==='af37_cuce_savasci')name='hammerDrop';
  else if(special&&id==='af37_dovus_ustasi')name='staffCounter';""")
edit("const STYLE={\n m10Fencing:", """const STYLE={
 m11Staff:{W:.30,R:.25,keys:[
    [-1,0,0,0,0,0,0,N,0,0,0],
    [-.60,-.028,.024,-5,-1,9,19,-78,14,22,0],
    [-.16,-.039,.030,-4,-1,12,21,-79,17,20,0],
    [0,.079,.016,11,3,35,2,-13,12,8,0],
    [.24,.064,.019,9,0,28,9,-16,12,9,0],
    [.60,.020,.010,3,0,12,14,-44,4,4,0],
    [1,0,0,0,0,0,0,N,0,0,0]]},
 m10Fencing:""")
edit("  const S=env.m10Fencing?STYLE.m10Fencing:env.m09Hammer?STYLE.m09Hammer:(STYLE[R.atk]||STYLE.slash);",
     "  const S=env.m11Staff?STYLE.m11Staff:env.m10Fencing?STYLE.m10Fencing:env.m09Hammer?STYLE.m09Hammer:(STYLE[R.atk]||STYLE.slash);")
edit("    if(P.m10Axis?.side===i)ax=P.m10Axis.axis;","""    if(P.m10Axis?.side===i)ax=P.m10Axis.axis;
    if(P.m11Axis?.side===i)ax=P.m11Axis.axis;""")
edit("  if(wA>.001&&tau!==null){\n    const [a,b,u]=interpKeys(S.keys,tau);","""  const m11=env.m11Staff&&K.name==='af37_dovus_ustasi'&&!env.dead&&R.w
    ? R.w.find(item=>item.h===R.wh&&item.t==='staff'&&item.c):null;
  P.m11Axis=null;
  if(m11){
    const g=R['h'+R.wh],z=m11.c,x=z[0]-g[0],y=z[1]-g[1],len=Math.hypot(x,y);
    if(len>0)P.m11Axis={side:W_,axis:[x/len,y/len],phi:Math.atan2(y,x*f)/D2R};
  }
  if(wA>.001&&tau!==null){
    const [a,b,u]=interpKeys(S.keys,tau);""")
edit("    const phi0=P.m10Axis?P.m10Axis.phi:P.m09Axis?P.m09Axis.phi:K.itemPhi0[W_],aN=",
     "    const phi0=P.m11Axis?P.m11Axis.phi:P.m10Axis?P.m10Axis.phi:P.m09Axis?P.m09Axis.phi:K.itemPhi0[W_],aN=")
edit("  env.m10Fencing=P.pose.m10Fencing===true;","""  env.m10Fencing=P.pose.m10Fencing===true;
  env.m11Staff=P.pose.m11Staff===true;""")
edit("AF285_DEFS.af37_dovus_ustasi={","""const afM11StaffContact=new WeakSet();
AF285_DEFS.af37_dovus_ustasi={""")
edit("    af285Dmg(u,t,u.atk*.9,true,'#ffe0b0');af285Knock(u,t,.022);", """    afM11StaffContact.add(c);
    af285Dmg(u,t,u.atk*.9,true,'#ffe0b0');af285Knock(u,t,.022);""")
edit("""  pose(s,p){
    if(s===AF285_WIND)return {dy:.03,dx:-.03*af285Ease(p),tau:-1+.5*p};
    if(s===AF285_CAST)return {dy:.02,dx:-.03+.09*p,tau:p*.5};
    return {dy:.02*(1-p),dx:.06*(1-p),tau:.5+.5*p};
  },
  vis:{wind:'parry_stance',cast:null,rec:null}""","""  pose(s,p,u){
    if(u._afBattleGhost)return null;
    if(s===AF285_WIND)return {m11Staff:true,tau:-1+.84*af285Ease(Math.min(1,p/.78))};
    if(s===AF285_CAST)return {m11Staff:true,tau:-.16+.10*af285Ease(p)};
    const c=u._af285C;
    return c&&afM11StaffContact.has(c)?{m11Staff:true,tau:p}:{tau:null};
  },
  vis:{wind:'parry_stance',cast:null,rec:null}""")
z=s
for b,a in reversed(undo):
 assert z.count(b)==1,b
 z=z.replace(b,a,1)
assert z.encode()==old
out.write_bytes(s.encode())
print(hashlib.sha256(out.read_bytes()).hexdigest())
