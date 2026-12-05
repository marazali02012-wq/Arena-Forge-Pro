#!/usr/bin/env python3
"""M10: original 2D duelist, fencing lunge on real contact."""
from pathlib import Path
import hashlib,sys
source,out=map(Path,sys.argv[1:]);old=source.read_bytes()
assert hashlib.sha256(old).hexdigest()=='9e0e9d9ed7f8c4410c3eb7cb5a839b1180679a267dfc7d75f85f5631edde1b48'
s=old.decode(); undo=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);undo.append((b,a))
edit("  hammerDrop:{life:.34,kick:.071,lean:.173,down:.152,p:4},","""  hammerDrop:{life:.34,kick:.071,lean:.173,down:.152,p:4},
  duelPoint:{life:.21,kick:.091,lean:.205,down:.019,p:3},""")
edit("  else if(special&&id==='af37_cuce_savasci')name='hammerDrop';","""  else if(special&&id==='af37_cuce_savasci')name='hammerDrop';
  else if(id==='af37_kizil_duellocu'&&source._af285DuelTarget===u&&source._af285DuelUntil>elapsed)name='duelPoint';""")
edit("const STYLE={\n m09Hammer:", """const STYLE={
 m10Fencing:{W:.28,R:.24,keys:[
   [-1,0,0,0,0,0,0,N,0,0,0],
   [-.52,-.047,.026,-4,-1,1,36,15,16,16,0],
   [-.14,-.038,.032,-2,-1,6,32,8,20,12,0],
   [0,.112,.024,14,-2,35,2,14,16,8,0],
   [.24,.085,.022,9,-2,27,10,11,17,12,0],
   [.60,.023,.008,3,-1,12,25,15,10,10,0],
   [1,0,0,0,0,0,0,N,0,0,0]]},
 m09Hammer:""")
edit("  const S=env.m09Hammer?STYLE.m09Hammer:(STYLE[R.atk]||STYLE.slash);",
     "  const S=env.m10Fencing?STYLE.m10Fencing:env.m09Hammer?STYLE.m09Hammer:(STYLE[R.atk]||STYLE.slash);")
edit("    if(P.m09Axis?.side===i)ax=P.m09Axis.axis;","""    if(P.m09Axis?.side===i)ax=P.m09Axis.axis;
    if(P.m10Axis?.side===i)ax=P.m10Axis.axis;""")
edit("  if(wA>.001&&tau!==null){\n    const [a,b,u]=interpKeys(S.keys,tau);","""  const m10=env.m10Fencing&&K.name==='af37_kizil_duellocu'&&!env.dead&&R.w
    ? R.w.find(item=>item.h===R.wh&&item.t==='sword'&&item.p.length>1):null;
  P.m10Axis=null;
  if(m10){
    const g=R['h'+R.wh],z=m10.p.at(-1),x=z[0]-g[0],y=z[1]-g[1],len=Math.hypot(x,y);
    if(len>0)P.m10Axis={side:W_,axis:[x/len,y/len],phi:Math.atan2(y,x*f)/D2R};
  }
  if(wA>.001&&tau!==null){
    const [a,b,u]=interpKeys(S.keys,tau);""")
edit("    const phi0=P.m09Axis?P.m09Axis.phi:K.itemPhi0[W_],aN=",
     "    const phi0=P.m10Axis?P.m10Axis.phi:P.m09Axis?P.m09Axis.phi:K.itemPhi0[W_],aN=")
edit("  env.m09Hammer=P.pose.m09Hammer===true;","""  env.m09Hammer=P.pose.m09Hammer===true;
  env.m10Fencing=P.pose.m10Fencing===true;""")
edit("AF285_DEFS.af37_kizil_duellocu={","""const afM10FencingContact=new WeakSet();
AF285_DEFS.af37_kizil_duellocu={""")
edit("""    u._afTgt=t;
    af285Dmg(u,t,u.atk*.58,true,'#ffc0a0');""","""    u._afTgt=t;
    afM10FencingContact.add(c);
    af285Dmg(u,t,u.atk*.58,true,'#ffc0a0');""")
edit("""    af285Effect(u,'ability_burst',t.x,.46,1,.80);
  }
};

function af285CoverDamage""","""    af285Effect(u,'ability_burst',t.x,.46,1,.80);
  },
  pose(s,p,u){
    if(u._afBattleGhost)return null;
    if(s===AF285_WIND)return {m10Fencing:true,tau:-1+.84*af285Ease(p)};
    if(s===AF285_CAST)return {m10Fencing:true,tau:-.16+.10*af285Ease(p)};
    const c=u._af285C;
    return c&&afM10FencingContact.has(c)?{m10Fencing:true,tau:p}:{tau:null};
  }
};

function af285CoverDamage""")
z=s
for b,a in reversed(undo):
 assert z.count(b)==1,b
 z=z.replace(b,a,1)
assert z.encode()==old
out.write_bytes(s.encode())
print(hashlib.sha256(out.read_bytes()).hexdigest())
