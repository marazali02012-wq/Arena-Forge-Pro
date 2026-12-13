"""Isolated render edits on top of Astra QA. Write only to a new file."""
from hashlib import sha256
from pathlib import Path
import sys

LOCAL = "7aac0af85d48a5a9571c9debda8ca195b3ae4c02166fe746aadcc80a02078fdb"
COMBINED = "3983bbafaa295721fc36d684b2c75bcd771d699428b01379f1e90356453da476"

GROUPS = {
    "cpu": [
        # Keep the original raster size. Filter the source once per texture, before
        # minification, instead of doing four texture reads per covered pixel.
        ("g.drawImage(K.img,0,0);\n a=g.getImageData(0,0,512,256).data;",
         """g.imageSmoothingEnabled=true;
 // Pixel centers in this cache correspond to integer UV boundaries.
 g.drawImage(K.img,-.5,-.5);
 a=g.getImageData(0,0,512,256).data;"""),
        ("Math.floor(u0+du1*t+du2*z))),sy=Math.max(0,Math.min(255,Math.floor(v0+dv1*t+dv2*z)))",
         "Math.round(u0+du1*t+du2*z)-1)),sy=Math.max(0,Math.min(255,Math.round(v0+dv1*t+dv2*z)-1))"),
        ("function af318SkinBake(K,M,V,cl,old){",
         """// putImageData copies synchronously. Share one bounded scratch allocation.
let afSkinScratch=new Uint8ClampedArray(0);
function af318SkinBake(K,M,V,cl,old){"""),
        ("const g=c.getContext('2d'),im=g.createImageData(w,h),out=im.data,tex=af318SkinTexture(K);",
         """const g=c.getContext('2d'),length=w*h*4;
 if(afSkinScratch.length<length)afSkinScratch=new Uint8ClampedArray(length);
 const out=afSkinScratch.subarray(0,length);out.fill(0);
 const im=new ImageData(out,w,h),tex=af318SkinTexture(K);"""),
        ("if((!e||age>48)&&af318SkinMade<4", "if((!e||age>48||e.hits!==(key._afHits||0))&&af318SkinMade<4"),
        ("if(n){e=n;af318SkinCache.set(key,e);",
         "if(n){e=n;e.hits=key._afHits||0;af318SkinCache.set(key,e);"),
        ("if(window.__AFP_TROPHY_ARENA_VIBRANCE===true&&'filter' in ctx)ctx.filter=afArenaTintFilter;",
         """if('filter' in ctx){
     const tone=window.__AFP_TROPHY_ARENA_VIBRANCE===true?afArenaTintFilter:'';
     const glow=flash&&flash[3]>0?'brightness('+(1+Math.min(.42,flash[3]))+')':'';
     ctx.filter=tone&&glow?tone+' '+glow:tone||glow||'none';
   }"""),
    ],
    "tone": [
        # Keep the shader in straight RGB through tone mapping. Saturation can
        # otherwise produce channels above alpha on translucent edges.
        ("rgb*=mix(1.,.84,smoothstep(.7,1.,vG));rgb=mix(rgb,uFl.rgb,uFl.a);",
         "rgb=(rgb-.5)*1.025+.5;rgb*=mix(1.,.84,smoothstep(.7,1.,vG));rgb=mix(rgb,uFl.rgb,uFl.a);"),
        ("gl_FragColor=vec4(rgb*c.a,c.a)*uA;", "gl_FragColor=vec4(clamp(rgb,0.,1.)*c.a,c.a)*uA;"),
        ("const R=K.rig;ctx.save();ctx.globalAlpha*=alpha;",
         """const R=K.rig;ctx.save();try{
  ctx.globalAlpha*=alpha;
  ctx.imageSmoothingEnabled=true;"""),
        ("ctx.save();ctx.transform(bt[0],bt[1],bt[2],bt[3],bt[4],bt[5]);",
         "ctx.save();try{ctx.transform(bt[0],bt[1],bt[2],bt[3],bt[4],bt[5]);"),
        ("bx[2]-bx[0],bx[3]-bx[1]);ctx.restore();}\n  ctx.restore();",
         "bx[2]-bx[0],bx[3]-bx[1]);}finally{ctx.restore();}}\n  }finally{ctx.restore();}"),
    ],
    "sampling": [
        ("if (bm) { const sc = img._afBmCell;",
         """// Avoid enlarging a reduced bitmap when the original contains more detail.
   const useBitmap = bm && (img._afBmCell >= meta.cell ||
     size * Math.abs(ctx.getTransform().a) <= img._afBmCell);
   if (useBitmap) { const sc = img._afBmCell;"""),
    ],
    "layers": [
        ("const sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);",
         """// Submit preceding rigs before painting the next foreground atlas.
  if(AF321.queueLength()){af321Flush();AF321.begin();}
  const sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);"""),
    ],
    "effects": [
        ("if(st.tau!==null&&st.tau>-.24&&st.tau<.32&&",
         "if((!st.trail.length||st.trail[st.trail.length-1][2]!==t)&&st.tau!==null&&st.tau>-.24&&st.tau<.32&&"),
        ("if(st.fxHits!==undefined&&!shooter){",
         "if(st.fxHits!==undefined&&(u._afHits||0)>st.fxHits&&!shooter){"),
    ],
    "queue": [
        ("function push(K,M,V,alpha,flash,cl,outline){const m=new Float32Array(M);",
         """// Keep pose snapshots independent until the batch is submitted.
const poseBuffers=[];
function push(K,M,V,alpha,flash,cl,outline){
  const i=queue.length;
  let m=poseBuffers[i];
  if(!m||m.length!==M.length){
    m=new Float32Array(M.length);
    if(i<96)poseBuffers[i]=m;
  }
  m.set(M);"""),
    ],
    "decode": [
        ("const want=t=>{if(t&&!AFP296_PRE.has(t)&&M.has(t)){AFP296_PRE.add(t);try{M.preload(t,true);}catch(_){}}};",
         """// Unplayed cards only need idle art. Active units request full clips on first draw.
  const want=t=>{if(t&&!AFP296_PRE.has(t)&&M.has(t)){try{M.preload(t,false);AFP296_PRE.add(t);}catch(_){}}};"""),
        ("for(const u of units)want(u.heroType);", "// Active units are handled by AFNewMinions.draw."),
    ],
    "entry": [
        ("lastPresentedFrame=last;if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=requestAnimationFrame(tick);af35EndMatchSetup();",
         """lastPresentedFrame=last;if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=requestAnimationFrame(tick);af35EndMatchSetup();
  // A paused or throttled first tick must not leave the scene behind the entry guard.
  if(playing&&!window.__AFPBattleSceneFrameReady&&gameMode!=='echo'){
    try{drawBackground();}catch(e){console.warn('Arena first paint',e);}
  }"""),
    ],
}

def build(source, names):
    digest=sha256(source).hexdigest()
    if digest not in {LOCAL, COMBINED}:
        raise ValueError("Unknown QA input")
    result = source
    applied = []
    for name in names:
        if digest==LOCAL and name=="cpu":
            continue
        edits=GROUPS[name]
        if digest==COMBINED:
            # 326 paints before the first tick and already has lane-depth barriers.
            if name in ("entry","layers"):
                continue
            if name=="queue":
                edits=[(a.replace("outline){","outline,grip=false){"),
                        b.replace("outline){","outline,grip=false){")) for a,b in edits]
            if name=="sampling":
                edits=[("const bm = !pawWalk && img.naturalWidth >= 1000 ? hdUse(img, type) : null;",
                        """const cached = !candidateAtlas && !pawWalk && img.naturalWidth >= 1000 ? hdUse(img, type) : null;
   const bm = cached && (img._afBmCell >= meta.cell ||
     size * Math.abs(ctx.getTransform().a) <= img._afBmCell) ? cached : null;""")]
        for a,b in edits:
            old,new = a.encode(),b.encode()
            if result.count(old)!=1 or new in result:
                raise ValueError((name,a))
            result = result.replace(old,new)
            applied.append((old,new))
    restored=result
    for old,new in reversed(applied):
        restored=restored.replace(new,old)
    if restored!=source:
        raise ValueError("Reverse mismatch")
    return result

if __name__=="__main__":
    result=build(Path(sys.argv[1]).read_bytes(),sys.argv[3:] or GROUPS)
    with open(sys.argv[2],"xb") as out:
        out.write(result)
