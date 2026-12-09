import hashlib,sys
from pathlib import Path
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=="920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c"
old=b"""function afpDrawAtlasUnit(u,R,C,x,y,px,k2){
  const sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);"""
code=Path(__file__).with_name('rim.js').read_bytes()
new=code+b"""function afpDrawAtlasUnit(u,R,C,x,y,px,k2){
  let sprite;
  if('filter' in ctx&&af317RearAtlasLight(u,x,y,px)){
    ctx.save();
    try{ctx.filter='brightness(1.24) saturate(1.12)';sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);}
    finally{ctx.restore();}
  }else sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);"""
assert src.count(old)==1
out=src.replace(old,new)
assert out.replace(new,old)==src
Path(sys.argv[2]).write_bytes(out)
print(hashlib.sha256(out).hexdigest())
