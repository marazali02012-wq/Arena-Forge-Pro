from pathlib import Path
import sys
source,destination=map(Path,sys.argv[1:])
s=source.read_text()
before="""/* 2D fallback (no WebGL): rigid body + rigid weapon layers with the same pose (no limb bending) */
function draw2D"""
after="""/* Low-profile Canvas only: cache the same color-only Arena filter on the source sheet,
   not on every transformed body and weapon. Do not cache shadows or change the WebGL path. */
const afArenaTintFilter='saturate(1.18) contrast(1.025)';
const afArenaTintBudget=8*1024*1024,afArenaTintCache=new Map();
let afArenaTintBytes=0;
function afArenaTintSheet(img){
  const cached=afArenaTintCache.get(img);
  if(cached){afArenaTintCache.delete(img);afArenaTintCache.set(img,cached);return cached.sheet;}
  const w=img.naturalWidth,h=img.naturalHeight,size=w*h*4;
  if(!w||!h||!Number.isSafeInteger(size)||size>afArenaTintBudget)return null;
  try{
    const sheet=document.createElement('canvas');sheet.width=w;sheet.height=h;
    const ink=sheet.getContext('2d');
    if(!ink||!('filter' in ink))return null;
    ink.filter=afArenaTintFilter;
    if(ink.filter==='none')return null;
    while(afArenaTintBytes+size>afArenaTintBudget){
      const key=afArenaTintCache.keys().next().value,old=afArenaTintCache.get(key);
      afArenaTintCache.delete(key);afArenaTintBytes-=old.size;old.sheet.width=old.sheet.height=0;
    }
    ink.drawImage(img,0,0);ink.filter='none';
    afArenaTintCache.set(img,{sheet,size});afArenaTintBytes+=size;return sheet;
  }catch(_){return null;}
}
/* 2D fallback (no WebGL): rigid body + rigid weapon layers with the same pose (no limb bending) */
function draw2D"""
assert s.count(before)==1
s=s.replace(before,after)
before="""  if('filter' in ctx)ctx.filter=(window.__AFP_TROPHY_ARENA_VIBRANCE===true)?'saturate(1.18) contrast(1.025)':'none';"""
after="""  const arena=window.__AFP_TROPHY_ARENA_VIBRANCE===true;
  const tint=arena&&LOW_POWER_DEVICE&&('filter' in ctx)?afArenaTintSheet(K.img):null;
  const art=tint||K.img;
  if('filter' in ctx)ctx.filter=arena&&!tint?afArenaTintFilter:'none';"""
assert s.count(before)==1
s=s.replace(before,after)
a=s.index('function draw2D');b=s.index('function drawQueued2D',a)
part=s[a:b];assert part.count('ctx.drawImage(K.img,')==2
s=s[:a]+part.replace('ctx.drawImage(K.img,','ctx.drawImage(art,',2)+s[b:]
pairs=[
 ('function draw2D(ctx,K,M,V,alpha,flash,outline){','function draw2D(ctx,K,M,V,alpha,flash,outline,lowCanvas=false){',1),
 ("arena&&LOW_POWER_DEVICE&&","arena&&lowCanvas&&",1),
 ("function drawQueued2D(ctx){","function drawQueued2D(ctx,lowCanvas=false){",1),
 ("q.alpha,q.flash,q.outline);drawn++","q.alpha,q.flash,q.outline,lowCanvas);drawn++",1),
 ("AF321.draw2D(ctx,K,M,V,1,flash,outline);","AF321.draw2D(ctx,K,M,V,1,flash,outline,LOW_POWER_DEVICE);",1),
 ("AF321.draw2D(ctx,K,M,V,fade,null);","AF321.draw2D(ctx,K,M,V,fade,null,null,LOW_POWER_DEVICE);",1),
 ("AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline);","AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline,LOW_POWER_DEVICE);",1),
 ("AF321.drawQueued2D(ctx);","AF321.drawQueued2D(ctx,LOW_POWER_DEVICE);",1),
 ("AF321.draw2D(ctx,K321,M,V,fade,null);","AF321.draw2D(ctx,K321,M,V,fade,null,null,LOW_POWER_DEVICE);",1),
]
for old,new,n in pairs:
 assert s.count(old)==n,old
 s=s.replace(old,new,n)
destination.write_text(s)
