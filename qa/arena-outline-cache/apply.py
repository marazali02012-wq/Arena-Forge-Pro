from pathlib import Path
import sys
src,dest=map(Path,sys.argv[1:]);s=src.read_text()
def one(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
one("/* 2D fallback (no WebGL): rigid body + rigid weapon layers with the same pose (no limb bending) */", """/* Rasterate stable, team-colored sprite parts once for low Canvas, never for placement ghosts.
   Blur radius is in device pixels, independent of the destination transform. Use the first
   eighth-pixel scale bin at or above the projected art scale, and pad to keep the full contour. */
const afPartOutlineCache=new Map(),afPartOutlineIds=new WeakMap();
const afPartOutlineLimit=4*1024*1024,afPartOutlinePad=5;
let afPartOutlineBytes=0,afPartOutlinePeak=0,afPartOutlineId=0,afPartOutlineHits=0,afPartOutlineMisses=0,afPartOutlineEvictions=0;
function afPartOutlineTile(src,sx,sy,sw,sh,scale,color){
  if(!Number.isFinite(scale)||scale<.09||scale>1||!(sw>0&&sh>0))return null;
  const bin=Math.ceil(scale*8),r=bin/8,p=afPartOutlinePad;
  const aw=Math.ceil(sw*r),ah=Math.ceil(sh*r),w=aw+p*2,h=ah+p*2,size=w*h*4;
  if(size>afPartOutlineLimit)return null;
  let id=afPartOutlineIds.get(src);if(!id){id=++afPartOutlineId;afPartOutlineIds.set(src,id);}
  const key=id+':'+[sx,sy,sw,sh,bin,color].join(':');
  const hit=afPartOutlineCache.get(key);
  if(hit){afPartOutlineCache.delete(key);afPartOutlineCache.set(key,hit);afPartOutlineHits++;return hit;}
  try{
    while(afPartOutlineBytes+size>afPartOutlineLimit){
      const key=afPartOutlineCache.keys().next().value,old=afPartOutlineCache.get(key);
      afPartOutlineCache.delete(key);afPartOutlineBytes-=old.size;afPartOutlineEvictions++;
      old.sheet.width=old.sheet.height=0;
    }
    const sheet=document.createElement('canvas');sheet.width=w;sheet.height=h;
    const ink=sheet.getContext('2d');if(!ink)return null;
    ink.imageSmoothingEnabled=true;ink.imageSmoothingQuality='high';
    ink.shadowColor=color;
    // Background blur is a device-pixel effect. Compensate if this tile is slightly larger
    // than its destination. Use the center of the bin, not per-frame continuous pose.
    ink.shadowBlur=1.25*r/Math.max(.09,(bin-.5)/8);
    ink.drawImage(src,sx,sy,sw,sh,p,p,aw,ah);
    const item={sheet,size,px:p*sw/aw,py:p*sh/ah};
    afPartOutlineCache.set(key,item);afPartOutlineBytes+=size;afPartOutlineMisses++;
    afPartOutlinePeak=Math.max(afPartOutlinePeak,afPartOutlineBytes);return item;
  }catch(_){return null;}
}
function afPartDraw(ctx,art,sx,sy,w,h,x,y,fast,color){
  if(fast){
    const m=ctx.getTransform(),scale=Math.max(Math.hypot(m.a,m.b),Math.hypot(m.c,m.d));
    const tile=afPartOutlineTile(art,sx,sy,w,h,scale,color);
    if(tile){ctx.shadowBlur=0;ctx.drawImage(tile.sheet,x-tile.px,y-tile.py,w+2*tile.px,h+2*tile.py);return;}
  }
  ctx.shadowBlur=color?1.25:0;
  ctx.drawImage(art,sx,sy,w,h,x,y,w,h);
}
/* 2D fallback (no WebGL): rigid body + rigid weapon layers with the same pose (no limb bending) */""")
a=s.index('function draw2D');b=s.index('function drawQueued2D',a);part=s[a:b]
p0=part
part=part.replace("""  if(outline){ctx.shadowColor='rgba('+Math.round(outline[0]*255)+','+Math.round(outline[1]*255)+','+Math.round(outline[2]*255)+','+outline[3]+')';ctx.shadowBlur=1.25;}""","""  const color=outline?'rgba('+Math.round(outline[0]*255)+','+Math.round(outline[1]*255)+','+Math.round(outline[2]*255)+','+outline[3]+')':null;
  if(color){ctx.shadowColor=color;ctx.shadowBlur=1.25;}
  const fast=!!tint&&!!color&&outline[3]===.28&&ctx.globalAlpha===1&&
    ctx.globalCompositeOperation==='source-over'&&ctx.shadowOffsetX===0&&ctx.shadowOffsetY===0;""")
part=part.replace("ctx.drawImage(art,0,0,256,256,0,0,256,256);","if(color)afPartDraw(ctx,art,0,0,256,256,0,0,fast,color);else ctx.drawImage(art,0,0,256,256,0,0,256,256);")
part=part.replace("ctx.drawImage(art,256+bx[0],bx[1],bx[2]-bx[0],bx[3]-bx[1],bx[0],bx[1],bx[2]-bx[0],bx[3]-bx[1]);","if(color)afPartDraw(ctx,art,256+bx[0],bx[1],bx[2]-bx[0],bx[3]-bx[1],bx[0],bx[1],fast,color);else ctx.drawImage(art,256+bx[0],bx[1],bx[2]-bx[0],bx[3]-bx[1],bx[0],bx[1],bx[2]-bx[0],bx[3]-bx[1]);")
assert part.count('afPartDraw(')==2 and 'const fast=' in part and p0!=part
s=s[:a]+part+s[b:]
one('hasGL:()=>{glInit();return !!gl;}};','partOutlineStats:()=>({bytes:afPartOutlineBytes,peak:afPartOutlinePeak,limit:afPartOutlineLimit,hits:afPartOutlineHits,misses:afPartOutlineMisses,evictions:afPartOutlineEvictions,entries:afPartOutlineCache.size}), hasGL:()=>{glInit();return !!gl;}};')
dest.write_text(s)
