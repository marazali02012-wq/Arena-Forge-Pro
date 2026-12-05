#!/usr/bin/env python3
"""M09: preserve the existing 2D hammer rig, align overhead contact and recoil."""
from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='da84f76f6deeeb9dbfc6600746fcacae78f67d3d245c542c261c39699e454788'
s=old.decode(); undo=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);undo.append((b,a))
edit("  shadowCut:{life:.25,kick:.119,lean:.285,down:.029,p:4},","""  shadowCut:{life:.25,kick:.119,lean:.285,down:.029,p:4},
  hammerDrop:{life:.34,kick:.071,lean:.173,down:.152,p:4},""")
edit("  else if(special&&id==='af37_golge_suikastci')name='shadowCut';","""  else if(special&&id==='af37_golge_suikastci')name='shadowCut';
  else if(special&&id==='af37_cuce_savasci')name='hammerDrop';""")
edit('"w":[{"h":"L","t":"hammer","p":[[46,155],[80,175]],"r":6,"c":[88,182],"cr":22}]',
     '"w":[{"h":"L","t":"hammer","p":[[46,155],[77,171],[98,181]],"r":6,"c":[98,181],"cr":22,"box":[61,145,126,216]}]')
atlas=Path(__file__).with_name('m09-split.webp').read_bytes()
assert hashlib.sha256(atlas).hexdigest()=='815d783ed16966758e9d38262e4e010f1cc804532f72a74aebedb32fdd05a769'
data='data:image/webp;base64,'+base64.b64encode(atlas).decode()
edit("function register(name,src,meta){\n  if(!RIGS[name]", "function register(name,src,meta){\n  if(name==='af37_cuce_savasci')src='"+data+"';\n  if(!RIGS[name]")
edit("const STYLE={\n slash:", """const STYLE={
 m09Hammer:{W:.42,R:.32,keys:[
   [-1,0,0,0,0,0,0,N,0,0,0],
   [-.57,-.014,.012,-4,-2,-54,-28,-112,6,8,0],
   [-.16,-.012,.013,-6,-2,-95,-56,-128,10,9,0],
   [0,.046,.033,12,5,79,18,40,14,7,0],
   [.23,.038,.037,11,4,65,14,48,12,5,0],
   [.58,.011,.018,5,0,29,5,38,6,0,0],
   [1,0,0,0,0,0,0,N,0,0,0]]},
 slash:""")
edit("  const S=STYLE[R.atk]||STYLE.slash;", "  const S=env.m09Hammer?STYLE.m09Hammer:(STYLE[R.atk]||STYLE.slash);")
edit("  const wA=st.wA;\n  if(wA>.001&&tau!==null){", """  const wA=st.wA;
  // The stock hammer is part of the sprite, not a separate item quad.
  // Its undefined item angle otherwise selects the unarmed/shortened arm path.
  const m09=env.m09Hammer&&K.name==='af37_cuce_savasci'&&!env.dead&&R.w
    ? R.w.find(item=>item.h===R.wh&&item.t==='hammer'&&item.c):null;
  P.m09Axis=null;
  if(m09){
    const g=R['h'+R.wh],x=m09.c[0]-g[0],y=m09.c[1]-g[1],len=Math.hypot(x,y);
    if(len>0)P.m09Axis={side:W_,axis:[x/len,y/len],phi:Math.atan2(y,x*f)/D2R};
  }
  if(wA>.001&&tau!==null){""")
edit("fistK=(R.fist&&isNaN(K.itemPhi0[W_]))", "fistK=(!P.m09Axis&&R.fist&&isNaN(K.itemPhi0[W_]))")
edit("    const phi0=K.itemPhi0[W_],aN=", "    const phi0=P.m09Axis?P.m09Axis.phi:K.itemPhi0[W_],aN=")
edit("    let ax=P.m01Grip&&i===0?m01BladeAxis(R):K.itemAxis[i];", """    let ax=P.m01Grip&&i===0?m01BladeAxis(R):K.itemAxis[i];
    if(P.m09Axis?.side===i)ax=P.m09Axis.axis;""")
edit("  let tau=P.pose.tau;", "  env.m09Hammer=P.pose.m09Hammer===true;\n  let tau=P.pose.tau;")
edit("AF285_DEFS.af37_cuce_savasci={","""const afM09HammerContact=new WeakSet();
AF285_DEFS.af37_cuce_savasci={""")
edit("    af285Dmg(u,t,u.atk*.7,true,'#ffd9a0');","""    afM09HammerContact.add(c);
    af285Dmg(u,t,u.atk*.7,true,'#ffd9a0');""")
edit("""  pose(s,p){
    if(s===AF285_WIND)return {dy:.02*p,dx:-.02*p,tau:-1+.95*p};
    if(s===AF285_CAST)return {dy:.03,dx:-.02+.06*p,tau:p*.4};
    return {dy:.03*(1-p),dx:.04*(1-p),tau:.4+.6*p};
  },
  vis:{wind:'hammer_raise',cast:null,rec:null}""","""  pose(s,p,u){
    if(u._afBattleGhost)return null;
    if(s===AF285_WIND){
      const raise=af285Ease(Math.min(1,p/.74));
      return {dy:.02*p,dx:-.02*p,tau:-1+.84*raise,m09Hammer:true};
    }
    if(s===AF285_CAST){
      const drop=af285Ease(Math.max(0,(p-.22)/.78));
      return {dy:.02+.01*p,dx:-.02+.06*p,tau:Math.min(-.063,-.16+.16*drop),m09Hammer:true};
    }
    const c=u._af285C;
    if(!c||!afM09HammerContact.has(c))return {tau:null};
    return {dy:.03*(1-p),dx:.04*(1-p),tau:p,m09Hammer:true};
  },
  vis:{wind:'hammer_raise',cast:null,rec:null}""")
back=s
for b,a in reversed(undo):
 assert back.count(b)==1
 back=back.replace(b,a,1)
assert back.encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
