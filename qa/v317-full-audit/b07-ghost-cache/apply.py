#!/usr/bin/env python3
"""Bound transparent drag-preview sources while keeping full-resolution art."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3])
d=src.read_bytes()
assert hashlib.sha256(d).hexdigest()=='dd8e57f51ae3c1c8382a39a6f864681f5ca02d0e711aa85e1efd1b6c1806e348'
needle=b'const afBattleGhostImageCache=new Map();\n'
assert d.count(needle)==1
d=d.replace(needle,needle+b"""const afBattleGhostLimit=8*1024*1024,afBattleGhostEntries=12;
let afBattleGhostBytes=0,afBattleGhostRecent=null;
function afBattleGhostForget(type,rec){
  if(afBattleGhostImageCache.get(type)!==rec)return;
  afBattleGhostImageCache.delete(type);afBattleGhostBytes-=rec.bytes;
  rec.image.onload=null;rec.image.onerror=null;
  try{rec.image.removeAttribute('src');}catch(_){}
}
function afBattleGhostTrim(keep){
  for(const [type,rec] of afBattleGhostImageCache){
    if(afBattleGhostImageCache.size<=afBattleGhostEntries&&afBattleGhostBytes<=afBattleGhostLimit)break;
    // A single unusually large source may remain while in use; do not reduce its quality.
    if(type!==keep)afBattleGhostForget(type,rec);
  }
}
""")
before=b"""    let rec=afBattleGhostImageCache.get(type);
    if(rec&&rec.src===src)return rec;
    const image=new Image();rec={src,image,ready:false,meta:null,failed:false};afBattleGhostImageCache.set(type,rec);
    image.onload=()=>{try{rec.meta=af320Measure(image);rec.ready=!!rec.meta;}catch(_){rec.failed=true;rec.ready=false;}};
    image.onerror=()=>{rec.failed=true;rec.ready=false;};
    image.src=src;
    if(image.complete&&image.naturalWidth){try{rec.meta=af320Measure(image);rec.ready=!!rec.meta;}catch(_){rec.failed=true;}}
    return rec;
"""
after=b"""    let rec=afBattleGhostImageCache.get(type);
    if(rec&&rec.src===src){
      if(afBattleGhostRecent!==type){afBattleGhostImageCache.delete(type);afBattleGhostImageCache.set(type,rec);afBattleGhostRecent=type;}
      return rec;
    }
    if(rec)afBattleGhostForget(type,rec);
    const image=new Image();rec={src,image,ready:false,meta:null,failed:false,bytes:0};
    afBattleGhostImageCache.set(type,rec);afBattleGhostRecent=type;afBattleGhostTrim(type);
    const finish=()=>{
      if(afBattleGhostImageCache.get(type)!==rec||rec.ready||rec.failed||!image.naturalWidth)return;
      try{rec.meta=af320Measure(image);rec.ready=!!rec.meta;if(!rec.ready){rec.failed=true;return;}
        rec.bytes=image.naturalWidth*image.naturalHeight*4;afBattleGhostBytes+=rec.bytes;
        afBattleGhostTrim(afBattleGhostRecent);
      }catch(_){rec.failed=true;rec.ready=false;}
    };
    image.onload=finish;
    image.onerror=()=>{if(afBattleGhostImageCache.get(type)===rec){rec.failed=true;rec.ready=false;}};
    image.src=src;
    if(image.complete&&image.naturalWidth)finish();
    return rec;
"""
assert d.count(before)==1
new=d.replace(before,after)
dst.write_bytes(new);print(hashlib.sha256(new).hexdigest())
