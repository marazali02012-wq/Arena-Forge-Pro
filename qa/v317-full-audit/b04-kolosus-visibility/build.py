#!/usr/bin/env python3
"""Build B04 visual-only Kolosus candidate from the exact B03 client."""
import hashlib, sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
a=src.read_bytes()
assert hashlib.sha256(a).hexdigest()=='5b75638de369858e9fee7c1663a336153f4d14881d117330f0163cf41c4c875e'
assert src.resolve()!=dst.resolve() and not dst.exists()
old=b"ctx.fillStyle=owner;ctx.beginPath();ctx.moveTo(x,y-Math.max(14,H*.028));ctx.lineTo(x+Math.max(13,H*.026),y);ctx.lineTo(x,y+Math.max(14,H*.028));ctx.lineTo(x-Math.max(13,H*.026),y);ctx.closePath();ctx.fill();const bw="
new=b"""/* B04: reuse the existing Kolosus atlas without creating a combat unit. */
  const atlas=afpColossusAtlasImageV36074('idle');
  let bossPainted=false;
  if(atlas&&atlas.naturalWidth%4===0&&atlas.naturalHeight>0&&atlas.naturalHeight%2===0){
   const sw=atlas.naturalWidth/4,sh=atlas.naturalHeight/2;
   const frame=Math.floor(Math.max(0,Number(elapsed)||0)*7)%8;
   const size=Math.min(H*.21,W*.14,y-H*.12);
   if(size>0){
    try{
     ctx.drawImage(atlas,(frame%4)*sw,Math.floor(frame/4)*sh,sw,sh,x-size/2,y-size,size,size);
     bossPainted=true;
    }catch(_){/* Keep the original crystal marker if the image cannot be drawn. */}
   }
  }
  if(!bossPainted){ctx.fillStyle=owner;ctx.beginPath();ctx.moveTo(x,y-Math.max(14,H*.028));ctx.lineTo(x+Math.max(13,H*.026),y);ctx.lineTo(x,y+Math.max(14,H*.028));ctx.lineTo(x-Math.max(13,H*.026),y);ctx.closePath();ctx.fill();}
  const bw="""
assert a.count(old)==1
b=a.replace(old,new,1)
assert b.count(new)==1 and b.replace(new,old,1)==a
with dst.open('xb') as out: out.write(b)
print(hashlib.sha256(b).hexdigest())
