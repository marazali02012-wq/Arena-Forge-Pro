from pathlib import Path
import hashlib,base64,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='4e84beb5573af8405bbe93111d9c0439ab3c4a751054440bde739aab75ce525d'
a=Path(__file__).with_name('ram-landing.webp').read_bytes()
assert a[:4]==b'RIFF' and a[8:12]==b'WEBP' and len(a)<50000
old="AF285_VFX.lib=function(f,p){"
new="""// M04 real landing mark: existing lib event/position and fallback stay intact.
const afM04LandingArt=new Image();
afM04LandingArt.src='data:image/webp;base64,"""+base64.b64encode(a).decode()+"""';
function afM04Land(f,p,c){
  const im=afM04LandingArt;
  if(!im.complete||im.naturalWidth!==528||im.naturalHeight!==210)return false;
  const age=p*f.life,span=.49;
  if(age>=span)return true;
  const frame=Math.min(11,Math.floor(Math.max(0,age/span)*12)),h=Math.min(38,c.px*.72),w=h*132/70;
  ctx.save();
  try{
    ctx.translate(c.x,c.y+c.px*.11);
    if(f.team==='enemy')ctx.scale(-1,1);
    ctx.drawImage(im,(frame%4)*132,(frame>>2)*70,132,70,-w/2,-h*.655,w,h);
  }finally{ctx.restore();}
  return true;
}
AF285_VFX.lib=function(f,p){"""
assert s.count(old)==1;s=s.replace(old,new,1)
a="  af285FxFrame(name,frame,pos.x,pos.y+2,(pos.px||c.px)*sc,1,f.team==='enemy');"
b="  if(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'&&afM04Land(f,p,c))return;\n"+a
assert s.count(a)==1;s=s.replace(a,b,1)
assert s.replace(b,a,1).replace(new,old,1).encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
