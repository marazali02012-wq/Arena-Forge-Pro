"""M08-specific render-only travel replacement. Leave shared X atlas and battle logic untouched."""
import hashlib,sys,base64
from pathlib import Path
src,dst=map(Path,sys.argv[1:]);b=src.read_bytes()
assert hashlib.sha256(b).hexdigest()=='43fe7a6013c0bc2f61eb948274288b8974e09f191921f6cb42a2dad5bcd84226'
image=Path(__file__).with_name('veil.webp').read_bytes()
assert image.startswith(b'RIFF') and len(image)<24500
s=b.decode();patches=[]
def one(a,v):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,v,1);patches.append((a,v))
one("AF285_VFX.shadow_dash=function(f,p){","""// M08 only: 3D-source shadow folds, baked once for Canvas.
let af310M08VeilImage;
function af310M08Veil(){
  if(!af310M08VeilImage){
    af310M08VeilImage=new Image();af310M08VeilImage.decoding='async';
    af310M08VeilImage.src='data:image/webp;base64,"""+base64.b64encode(image).decode()+"""';
  }
  return af310M08VeilImage;
}
function af310M08DrawVeil(f,p){
  const im=af310M08Veil();
  if(!im.complete||im.naturalWidth!==704||im.naturalHeight!==64)return false;
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),dist=Math.abs(b.x-a.x);
  if(dist<4)return false;
  const dir=b.x>=a.x?1:-1,w=dist+a.px*.22,h=a.px*.64,k=Math.min(7,Math.floor(Math.max(0,p)*8));
  ctx.save();
  try{
    ctx.globalAlpha*=.92*(1-p*.82);
    ctx.translate((a.x+b.x)*.5,(a.y+b.y)*.5-a.px*.32);
    if(dir<0)ctx.scale(-1,1);
    ctx.drawImage(im,k*88,0,88,64,-w*.5,-h*.46,w,h);
  }finally{ctx.restore();}
  return true;
}
AF285_VFX.shadow_dash=function(f,p){
  if(f.card==='af37_golge_suikastci'&&af310M08DrawVeil(f,p))return;""")
one("onWind(u,c){af285LibEmit(u,'fx_shadow_strike',u.x,u.lane,this.wind,0,2,1.3);}", "onWind(u,c){af310M08Veil();af285LibEmit(u,'fx_shadow_strike',u.x,u.lane,this.wind,0,2,1.3);}")
back=s
for a,v in reversed(patches):back=back.replace(v,a,1)
assert back.encode()==b
with dst.open('xb') as f:f.write(s.encode())
print(hashlib.sha256(s.encode()).hexdigest())
