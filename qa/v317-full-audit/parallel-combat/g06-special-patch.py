from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest() == '585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
s=src.decode()
def once(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b)
once("""    else if(age>=0&&age<.23)env.m03Phase=age/.23;
  }
  if(K.name===u.heroType)""","""    else if(age>=0&&age<.23)env.m03Phase=age/.23;
  }else if(u.heroType==='af37_orman_okcu'&&!u._afBattleGhost&&!stun&&u.hp>0){
    const pose=af285PoseOf(u);
    if(pose?.s===AF285_WIND)env.m03Phase=-1+pose.p;
    else if(pose?.s===AF285_CAST)env.m03Phase=Math.min(1,(elapsed-u._af285A)/.23);
  }
  if(K.name===u.heroType)""")
once("""AF285_DEFS.af37_orman_okcu={
""","""const afG06FrozenArrowVisual=new WeakMap();
AF285_DEFS.af37_orman_okcu={
""")
once("""  plan(u){const t=af285Front(u,.28)[0];return t?{t}:null;},
  onCast(u,c){af285Emit('scout_arrow',u,{x1:c.x,life:this.cast});},""","""  plan(u){const t=af285Front(u,.28)[0];return t?{t}:null;},
  onCast(u,c){const f=af285Emit('scout_arrow',u,{x1:c.x,life:this.cast});afG06FrozenArrowVisual.set(f,{u,c});},""")
once("""/* ===== v2.98 SPRITE YETENEK EFEKTLERİ =====""","""/* G06: use the real Donduran Ok event and standard arrow render. No legacy lines. */
{
 const old=AF285_VFX.scout_arrow;
 AF285_VFX.scout_arrow=function(f,p){
  const visual=afG06FrozenArrowVisual.get(f);
  if(!visual||f.card!=='af37_orman_okcu')return old(f,p);
  const {u,c}=visual,v=u._vis,t=c.t;
  if(!visual.from){
    const {K,M,V}=u._af321||{};
    if(!K||!M||!V||!v)return;
    const side=K.rig.wh,i=side==='L'?0:1,h=K.rig['h'+side];
    visual.from=AF321.bonePoint(K,M,AF321.BONES.WP[i],h[0],h[1],V);
  }
  const q=af285At(f.lane,f.x1),tx=t&&t.lane===f.lane&&Number.isFinite(t._vis?.x)?t._vis.x:q.x;
  const ty=t&&t.lane===f.lane?laneY(f.lane,tx)-af320ChestY(t):q.y-q.px*.55;
  af321DrawShot({kind:'arrow',team:f.team,color:'#b3efff'},visual.from[0],visual.from[1],tx,ty,p,1);
 };
}
/* ===== v2.98 SPRITE YETENEK EFEKTLERİ =====""")
Path(sys.argv[2]).write_bytes(s.encode())
