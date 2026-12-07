import base64,hashlib,sys
from pathlib import Path
src, art, out = map(Path,sys.argv[1:])
s=src.read_bytes()
assert hashlib.sha256(s).hexdigest()=='28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687'
blob=art.read_bytes()
assert 500<len(blob)<20000 and blob.startswith(b'RIFF') and blob[8:12]==b'WEBP'
needle=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert s.count(needle)==1
assert s.index(b'window.__AFP297RemovedFx=')<s.index(needle)
e=b"""
// New cast art after legacy effect cleanup. Do not re-enable the old strokes.
let af316BonePlate=null;
const af316BoneStock=AF285_VFX.bone_wall;
AF285_VFX.bone_wall=function(f,p){
  if(f.card!=='af37_iskelet_kalkanli')return af316BoneStock(f,p);
  if(!af316BonePlate){
    af316BonePlate=new Image();
    af316BonePlate.src='data:image/webp;base64,"""+base64.b64encode(blob)+b"""';
  }
  const img=af316BonePlate;
  if(!img.complete||!img.naturalWidth)return af316BoneStock(f,p);
  const at=af285At(f.lane,f.x0), dir=f.team==='ally'?1:-1;
  const fade=Math.min(1,p*8)*Math.min(1,(1-p)*3.8);
  const rise=Math.min(1,p*5), w=at.px*(.69+.08*rise), h=w*img.naturalHeight/img.naturalWidth;
  ctx.globalAlpha=fade;
  ctx.translate(at.x+dir*at.px*.61,at.y+at.px*.025);
  ctx.scale(dir,1);
  ctx.drawImage(img,-w*.5,-h+(1-rise)*h*.31,w,h);
};
"""
s=s.replace(needle,e+needle,1)
assert s.replace(e+needle,needle,1)==src.read_bytes()
assert b'window.qaBoneVFX=' not in s
out.write_bytes(s)
print(hashlib.sha256(s).hexdigest())
