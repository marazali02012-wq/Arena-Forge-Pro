"""Do not reset a background cache bitmap twice per same-size repaint."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3]); d=src.read_bytes()
assert hashlib.sha256(d).hexdigest()=='8fa46e14eca36bd5bffafd8bea577c6386ee84b8ccc8acf77aa5adae75b99d5a'
a=b"""  battlefieldCacheCanvas.width=canvas.width;battlefieldCacheCanvas.height=canvas.height;
  const cacheCtx=battlefieldCacheCanvas.getContext('2d',{alpha:false});
  if(cacheCtx)cacheCtx.drawImage(canvas,0,0);
"""
b=b"""  const resizeW=battlefieldCacheCanvas.width!==canvas.width;
  const resizeH=battlefieldCacheCanvas.height!==canvas.height;
  if(resizeW)battlefieldCacheCanvas.width=canvas.width;
  if(resizeH)battlefieldCacheCanvas.height=canvas.height;
  const cacheCtx=battlefieldCacheCanvas.getContext('2d',{alpha:false});
  if(cacheCtx){
    // Preserve the cleared backing store of a fresh repaint, without reallocating it.
    if(!resizeW&&!resizeH)cacheCtx.clearRect(0,0,battlefieldCacheCanvas.width,battlefieldCacheCanvas.height);
    cacheCtx.drawImage(canvas,0,0);
  }
"""
i=d.index(b"function drawBackground(){"); j=d.index(b"/* v3.21: the v2.21",i)
assert d[i:j].count(a)==1
f=d[:i]+d[i:j].replace(a,b)+d[j:];dst.write_bytes(f);print(hashlib.sha256(f).hexdigest())
