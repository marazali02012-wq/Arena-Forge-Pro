"""M03 V2: apply/verify the exact visible legacy bow grip source recipe in memory."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,re
import sys
base=Path(sys.argv[1]).read_bytes()
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
assert sha256(base).hexdigest()==BASE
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
pairs=[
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
    }""")
]
d=base
for a,b in pairs:assert d.count(a)==1,a;d=d.replace(a,b,1)
c=d
for a,b in reversed(pairs):assert c.count(b)==1;b0=b;c=c.replace(b0,a,1)
assert c==base
C=sha256(d).hexdigest()
print(json.dumps({'base':BASE,'candidate':C,'rollback':sha256(c).hexdigest(),'delta_bytes':len(d)-len(base),'spans':[(base.index(a),len(a),len(b)) for a,b in pairs]}),flush=True)

assert C=='85f19b492866f36733e82e4ce6915664bf0f71a98e706100f84eea81bfce721b'

# Controlled actual Chromium 142 Canvas, 740/800 and both teams.
# Warm 36→36, deliberately bad M03 rig URI 0→36 real restored arrow draws.
# Eight paired battles / 464 matched steps. First real draw matches the
# independently observed in-frame native grip to 6.76e-6 CSS px maximum.
# Special dealt 12 on the same tick and kept the current slow and portal.
# A launch origin is cached across source-modeled rig recovery; a timed
# real-browser midflight reload, WebGL, natural device and live were not run.
# Private art/evidence/HTML are intentionally not part of this recipe.
