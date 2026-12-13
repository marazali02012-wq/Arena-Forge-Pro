"""Offline Astra QA delta for the exact 2773f20 combined HTML. No release changes."""
import hashlib
import sys
from pathlib import Path

BASE = 'c187e87ac447c46ef12d4bc78753d111abb62edc4e3d5450a72554dcaa5305e9'
EDITS = [
    ("let battlefieldCacheCanvas=null,battlefieldCacheKey='',battlefieldBackgroundRenders=0;",
     """let battlefieldCacheCanvas=null,battlefieldCacheKey='',battlefieldBackgroundRenders=0;
// Restoring a 2D context resets its backing pixels and transform. Paused
// battles do not have a rendering tick to repair this frame automatically.
canvas.addEventListener('contextrestored',()=>{
  battlefieldCacheCanvas=null;battlefieldCacheKey='';
  ctx.setTransform(DPR,0,0,DPR,0,0);
  if(playing&&window.__AFPBattleSceneFrameReady)draw(0);
});"""),
    ("""const af318SkinCache=new WeakMap(),af318TextureCache=new WeakMap();""",
     """const af318SkinCache=new WeakMap(),af318TextureCache=new Map();
// 512 x 256 RGBA. Avoid retaining all historical roster textures, but do
// not evict a larger active crowd only to decode it again next frame.
function afRigTexture(K,a,arena){
 const now=performance.now();
 if(af318TextureCache.size>=12){
   for(const [kind,item] of af318TextureCache){
     if(now-item.used>2000)af318TextureCache.delete(kind);
   }
 }
 // Match uTone and the lower-body lighting ramp in the WebGL fragment shader.
 // Keep straight-alpha samples until the existing weapon compositing step.
 const tone=K.rig.tone||[1,1],sat=Math.min(1.24,tone[1]*(arena?1.18:1.10));
 const lut=new Float32Array(256);
 for(let i=0;i<256;i++)lut[i]=Math.pow(i/255,tone[0])*255;
 for(let y=0;y<256;y++){
   const v=(y+1-K.meta.base)/(K.Hs*.22)+1;
   const shade=1-.16*sstep(.7,1,v);
   for(let j=y*2048,end=j+2048;j<end;j+=4){
     if(!a[j+3])continue;
     const r=lut[a[j]],g=lut[a[j+1]],b=lut[a[j+2]];
     const l=r*.2126+g*.7152+b*.0722;
     a[j]=((l+(r-l)*sat-127.5)*1.025+127.5)*shade;
     a[j+1]=((l+(g-l)*sat-127.5)*1.025+127.5)*shade;
     a[j+2]=((l+(b-l)*sat-127.5)*1.025+127.5)*shade;
   }
 }
 const entry={pixels:a,arena,used:now};
 af318TextureCache.set(K,entry);
 return a;
}"""),
    ("let a=af318TextureCache.get(K);if(a)return a;",
     """const arena=window.__AFP_TROPHY_ARENA_VIBRANCE===true;
 const entry=af318TextureCache.get(K);
 if(entry&&entry.arena===arena){entry.used=performance.now();return entry.pixels;}"""),
    ("a=g.getImageData(0,0,512,256).data;af318TextureCache.set(K,a);return a;",
     "return afRigTexture(K,g.getImageData(0,0,512,256).data,arena);"),
    ("""     const tone=window.__AFP_TROPHY_ARENA_VIBRANCE===true?afArenaTintFilter:'';
     const glow=flash&&flash[3]>0?'brightness('+(1+Math.min(.42,flash[3]))+')':'';
     ctx.filter=tone&&glow?tone+' '+glow:tone||glow||'none';""",
     """     // Static tone is already baked. Preserve the P2 clip and live hit pulse.
     ctx.filter=flash&&flash[3]>0?'brightness('+(1+Math.min(.42,flash[3]))+')':'none';"""),
    ("""function af318SkinBegin(){af318SkinBudgetStart=performance.now();af318SkinMade=0;}""",
     """// Reserve first access for a skipped, overdue unit. Do not reorder painting.
let afSkinTurn=null,afSkinNext=null,afSkinWait=0;
function af318SkinBegin(){
 af318SkinBudgetStart=performance.now();af318SkinMade=0;
 afSkinTurn=afSkinNext;afSkinNext=null;afSkinWait=0;
}
function afSkinAnkle(K,M,i){
 const f=i?K.rig.fR:K.rig.fL,o=SH[i]*6;
 return M[o]*f[0]+M[o+2]*f[1]+M[o+4];
}"""),
    (""" const age=e?now-e.time:Infinity;
 if((!e||age>48||e.hits!==(key._afHits||0))&&af318SkinMade<4&&(af318SkinMade===0||now-af318SkinBudgetStart<7)){
   const n=af318SkinBake(K,M,V,cl,e);if(n){e=n;e.hits=key._afHits||0;af318SkinCache.set(key,e);af318SkinMade++;diag.cpuSkinBakes=(diag.cpuSkinBakes||0)+1;}
 }
 if(!e)return false;
 ctx.save();try{
   ctx.globalAlpha*=alpha;ctx.translate(V[4],V[5]);ctx.scale(V[0]/e.q,V[3]/e.q);""",
     """ const st=key._af321,phase=st?.p||0,side=phase<.5?0:1;
 const tick=st?.lastT,hits=key._afHits||0;
 const walking=st?.wW>.48&&st.wA<.1&&!st.hurt&&!key._af285S&&
    !K.rig.wings&&K.rig.fL&&K.rig.fR;
 const simAge=e?(tick-e.tick)*1000:Infinity;
 const age=e?Math.max(now-e.time,Number.isFinite(simAge)?simAge:0):Infinity;
 const changed=!e||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane;
 const due=changed||age>48||(walking&&simAge>=30&&phase!==e.phase);
 if(afSkinTurn===key)afSkinTurn=null;
 if(due&&(!afSkinTurn||changed)&&af318SkinMade<4&&(af318SkinMade===0||now-af318SkinBudgetStart<7)){
   const n=af318SkinBake(K,M,V,cl,e);
   if(n){
     e=n;e.hits=hits;e.tick=tick;e.scale=V[0];e.lane=key.lane;
     e.phase=phase;e.side=side;e.planted=!!walking;
     if(walking)e.ankle=afSkinAnkle(K,M,side);
     af318SkinCache.set(key,e);af318SkinMade++;diag.cpuSkinBakes=(diag.cpuSkinBakes||0)+1;
   }
 }else if(due&&age>afSkinWait){
   afSkinWait=age;afSkinNext=key;
 }
 if(!e)return false;
 // Only compensate short holds in the same support phase. Never drag a
 // planted foot through a turn, lunge, lane change, lift or teleport.
 let shift=0;
 if(walking&&e.planted&&!changed&&e.side===side&&phase%0.5<st.sf&&
    phase>=e.phase&&phase-e.phase<.24&&simAge>0&&simAge<100){
   const limit=K.Hs*.075;
   shift=V[0]*clamp(afSkinAnkle(K,M,side)-e.ankle,-limit,limit);
 }
 ctx.save();try{
   ctx.globalAlpha*=alpha;ctx.translate(V[4]+shift,V[5]);ctx.scale(V[0]/e.q,V[3]/e.q);""")
]

def build(source):
    if hashlib.sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected 2773f20 combined candidate')
    result=source
    for before,after in EDITS:
        if result.count(before.encode())!=1 or after.encode() in result:
            raise ValueError(before[:60])
        result=result.replace(before.encode(),after.encode())
    reverse=result
    for before,after in reversed(EDITS):
        reverse=reverse.replace(after.encode(),before.encode())
    if reverse!=source:
        raise ValueError('Unexpected changes')
    return result

if __name__=='__main__':
    result=build(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2],'xb') as f:
        f.write(result)
    print(hashlib.sha256(result).hexdigest())
