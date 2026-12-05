"""Anchor the M02 shield move and the first grounded walking step; no combat change."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:]);old=src.read_bytes()
assert hashlib.sha256(old).hexdigest()=='3489a2018374345812f6f96ab417c58a09105eda4a8ecc4b15b1798e421efc2f'
s=old.decode(); changes=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);changes.append((b,a))
edit("  const px=af320BodyPx(R,u.lane)*(u._af205Boss?1.32:1),x=laneX(u.x)+af285PoseDX(u,px)+af310ArcherVisualDX(u,px),k2=px/C.h;","""  const plantedM02=u.heroType==='af37_agir_zirhli'&&afM02Planted(u);
  const px=af320BodyPx(R,u.lane)*(u._af205Boss?1.32:1),x=laneX(u.x)+(plantedM02?0:af285PoseDX(u,px))+af310ArcherVisualDX(u,px),k2=px/C.h;""")
edit("    +af304LaneDY((u._afSkeletonCloneSide||0)*px*.15+af34034MeleeFlankOffset(u,px))+af285PoseDY(u,px);",
     "    +af304LaneDY((u._afSkeletonCloneSide||0)*px*.15+af34034MeleeFlankOffset(u,px))+(plantedM02?0:af285PoseDY(u,px));")
edit("const afM02Slams=new WeakMap(),afM02Reacts=new WeakMap();","""const afM02Slams=new WeakMap(),afM02Reacts=new WeakMap();
function afM02Planted(u){
  if(!u.hp||u._afBattleGhost||!af285Free(u)||af321Mode==='legacy'||!af321Ready('af37_agir_zirhli'))return false;
  const c=u._af285C,h=afM02Slams.get(u);
  return !!(c&&!c.done&&elapsed<c.hitAt&&af285PoseOf(u)||
            h&&u.lane===h.lane&&elapsed>=h.t&&elapsed-h.t<=.325);
}""")
edit("  const dX=env.X-st.lastX;st.lastX=env.X;","""  const dX=env.X-st.lastX;st.lastX=env.X;
  const firstM02Weight=st.wW;""")
edit("  const feet=[[0,0],[0,0]],feetA=[[0,0],[0,0]];","""  const feet=[[0,0],[0,0]],feetA=[[0,0],[0,0]];
  const m02NormalWalk=K.name==='af37_agir_zirhli'&&!env.dead&&!env.stun&&!env.m02React&&
    !Number.isFinite(env.m02Ult)&&Math.abs(dX)<env.pxCss*.13&&dX*env.facing>0;
  const m02LiftOff=m02NormalWalk&&moving&&st.hasPose&&firstM02Weight<.12&&!st.m02March;
  if(m02LiftOff)st.m02March=[null,null];
  if(st.m02March&&(!moving||!m02NormalWalk)&&firstM02Weight<.12)st.m02March=null;""")
edit("      feet[i][0]=(off+cx)*wW;feet[i][1]=((K.footSole?K.footSole.g-K.footSole.o[i]:K.groundY)-rest[1]-lift)*wW;}","""      feet[i][0]=(off+cx)*wW;
      if(st.m02March&&m02NormalWalk&&moving){
        if(m02LiftOff){
          const prev=apply(st.M,SH[i]*6,rest[0],rest[1])[0];
          st.m02March[i]={d:clamp((prev-rest[0])*f-dFw-(off+cx),-54,54),q,prevQ:q};
        }
        const pin=st.m02March[i];
        if(pin){
          if(q+.0001<pin.prevQ)st.m02March[i]=null;
          else{
            pin.prevQ=q;const from=Math.max(sf,pin.q);
            feet[i][0]=off+cx+pin.d*(1-sstep(from,1,q));
          }
        }
      }
      feet[i][1]=((K.footSole?K.footSole.g-K.footSole.o[i]:K.groundY)-rest[1]-lift)*wW;}""")
edit("  solve(K,P,st.M);\n  return st.M;","  solve(K,P,st.M);st.hasPose=true;\n  return st.M;")
r=s
for b,a in reversed(changes):
 assert r.count(b)==1
 r=r.replace(b,a,1)
assert r.encode()==old
dst.write_bytes(s.encode())
print(hashlib.sha256(dst.read_bytes()).hexdigest())
