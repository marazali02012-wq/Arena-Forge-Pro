#!/usr/bin/env python3
"""Stage M03 and M16 on exact18; never promote to production. Usage: BASE9 BASE18 FACET OUTPUT."""
import hashlib,re,sys,subprocess,json,itertools
from pathlib import Path
H=lambda x:hashlib.sha256(x).hexdigest()
BASE9='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
BASE18='050520e3637703710b30f0889bb8665c6439f283428a83bd838cba7bea13be4c'
EXPECTED={'M03':'85f19b492866f36733e82e4ce6915664bf0f71a98e706100f84eea81bfce721b','M16':'9ef78f98de8386d32d78c002f6749ad827f83897ab30c5352925147c6d12c986'}
def recipes(facet):
 assert H(facet)=='58dbee23864796c7e3750fc2ef462e512e87950a5562338421dbc728793117e3'
 helpers=b"""const afG06LegacyBowFrame=new WeakMap();
function afG06LegacyBowLocal(kind,img,m,x0,y0,w,h){
  if(kind!=='af37_orman_okcu'||img.naturalWidth!==256||img.naturalHeight!==256)return null;
  const src=img.currentSrc||img.src,pack=window.AFArt?.pack?.['minion.full.af37_orman_okcu'];
  if(!src||src!==pack||src.length!==23471)return null;
  const sig=[.03,.13,.23,.33,.43,.53,.63,.73,.83,.93].map(x=>src.slice(Math.floor(src.length*x),Math.floor(src.length*x)+8)).join('');
  if(sig!=='MAWeOE94DQYTvU4DU6nX6ockOovT2yQ+GgpXuutwVr6XhZzCq7dlwejqLHrifG0jrS9FQznMTuaAmuV/')return null;
  const rig=AF321.RIGS[kind],g=rig?.hR;
  if(rig?.wh!=='R'||!g||g[0]!==188||g[1]!==145)return null;
  return [x0+(g[0]-m.b.x)*w/m.b.w,y0+(g[1]-m.b.y)*h/m.b.h];
}
function afG06LegacyBowProject(g,x,y,flip,artF,lunge,bob,lean,breath){
  if(!g)return null;
  const dx=g[0]*flip*(artF<0?-1:1),dy=g[1]*(1+breath),c=Math.cos(lean),s=Math.sin(lean);
  return [x+flip*lunge+c*dx-s*dy,y-bob+s*dx+c*dy];
}
"""
 bow=[
 (b'function af320DrawSprite(kind,px,glow){',helpers+b'function af320DrawSprite(kind,px,glow,gripReceipt){'),
 (b'  ctx.drawImage(cv,x0,y0,dw/dpr,dh/dpr);\n  if(glow>0)',b"""  ctx.drawImage(cv,x0,y0,dw/dpr,dh/dpr);
  if(gripReceipt)gripReceipt.point=afG06LegacyBowLocal(kind,item.image,m,x0,y0,dw/dpr,dh/dpr);
  if(glow>0)"""),
 (b'let top=0;\n  { // v3.20 drew left-facing art',b"""let top=0,afG06LegacyGrip=null;
  { // v3.20 drew left-facing art"""),
 (b'    ctx.save();if(artF<0)ctx.scale(-1,1);top=af320DrawSprite(R.kind,px,hurtGlow);ctx.restore(); }',
 b"""    const gripReceipt=u.heroType==='af37_orman_okcu'?{}:null;
    ctx.save();if(artF<0)ctx.scale(-1,1);top=af320DrawSprite(R.kind,px,hurtGlow,gripReceipt);ctx.restore();
    if(gripReceipt?.point)afG06LegacyGrip=afG06LegacyBowProject(gripReceipt.point,x,y,R.flip,artF,lunge,bob,lean,breath); }"""),
 (b'  u._vis={x,y,top:top*1.0,px,cls:R.cls,C,k2,blue};',
 b"""  u._vis={x,y,top:top*1.0,px,cls:R.cls,C,k2,blue};
  if(u.heroType==='af37_orman_okcu')afG06LegacyBowFrame.set(u,{v:u._vis,from:afG06LegacyGrip});"""),
 (b"""    if(!K||!M||!V||!v)return;
    const side=K.rig.wh,i=side==='L'?0:1,h=K.rig['h'+side];
    visual.from=AF321.bonePoint(K,M,AF321.BONES.WP[i],h[0],h[1],V);""",
 b"""    if(!v)return;
    const legacy=afG06LegacyBowFrame.get(u);
    if(legacy?.v===v){
      if(!legacy.from||!(u.hp>0)||u.lane!==f.lane||u._afBattleGhost||u._afp177CaptiveBy||
         u._afp177CaptiveUntil>elapsed||af264Hidden(u)||af264Buried(u)||
         !Number.isFinite(f.x0)||!Number.isFinite(f.x1))return;
      visual.from=legacy.from;
    }else{
      if(!K||!M||!V)return;
      const side=K.rig.wh,i=side==='L'?0:1,h=K.rig['h'+side];
      visual.from=AF321.bonePoint(K,M,AF321.BONES.WP[i],h[0],h[1],V);
    }""")]
 defs=b"""const afM16CueOwners=new WeakMap();
function afM16DrawConfirmed(){
 if(af285Lite())return;
 for(const f of af285Fx){
  const z=afM16CueOwners.get(f); if(!z)continue;
  const p=(elapsed-f.t0)/f.life;if(!(p>=0&&p<.77))continue;
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,z.origin),s=Math.min(a.px,59);
  const gap=Math.min(s*.42,Math.abs(a.x-b.x)*.60);
  afM16Facet(a.x-z.dir*gap,a.y-s*.43,s,z.dir,p/.77,true);
 }
}
"""
 before=b"""    af285Dmg(u,t,u.atk*.65,true,'#f6e4bd');
    af285Emit('bone_wall',u,{x0:t.x,life:.44});"""
 after=b"""    const dealt=af285Dmg(u,t,u.atk*.65,true,'#f6e4bd');
    const f=af285Emit('bone_wall',u,{x0:t.x,life:.44});
    if(dealt>0)afM16CueOwners.set(f,{origin:u.x,dir:Math.sign(t.x-u.x)||af285Dir(u),uid:u.uid});"""
 insert=b'const afBulkFx4Draws=[afM49RootDraw,'
 changed=b'const afBulkFx4Draws=[afM16DrawConfirmed,afM49RootDraw,'
 return {'M03':bow,'M16':[(before,after),(insert,facet+defs+changed)]}
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,(a[:100],s.count(a))
  s=s.replace(a,b,1)
 return s
def reverse(s,ops):return apply(s,[(b,a) for a,b in reversed(ops)])
def main():
 nine,base,facet=map(lambda p:Path(p).read_bytes(),sys.argv[1:4]);assert H(nine)==BASE9 and H(base)==BASE18
 groups=recipes(facet);o=base;ops=[]
 for k,edits in groups.items():
  separate=apply(nine,edits);assert H(separate)==EXPECTED[k],(k,H(separate));assert reverse(separate,edits)==nine
  o=apply(o,edits);ops+=edits
 assert reverse(o,ops)==base
 for order in itertools.permutations(groups):
  c=base
  for k in order:c=apply(c,groups[k])
  assert c==o
 pat=rb'<script\b([^>]*)>(.*?)</script\s*>';a,b=re.findall(pat,base,re.S|re.I),re.findall(pat,o,re.S|re.I);assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
 for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
 with Path(sys.argv[4]).open('xb') as f:f.write(o)
 print(json.dumps({'base':H(base),'candidate':H(o),'bytes':len(o),'standalone':EXPECTED,'changed_scripts':changed,'rollback_exact':True,'order_equal':True,'syntax':'PASS','status':'STAGED_NOT_ACCEPTED'},indent=2))
if __name__=='__main__':main()
