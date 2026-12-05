from pathlib import Path
import hashlib,base64,sys
p,q=map(Path,sys.argv[1:]);s0=p.read_bytes();s=s0.decode()
assert hashlib.sha256(s0).hexdigest()=='be3f1e53e7eea9e54fb932c31b926516a499adcab7887edd614dfc5a56c85c3a'
a=Path(__file__).with_name('wind-contact.webp').read_bytes()
assert a[:4]==b'RIFF' and a[8:12]==b'WEBP' and len(a)<15000
old='AF285_VFX.lib=function(f,p){'
new="""// Alize's original approved warp/wind animation is not replaced.
const afM05ContactArt=new Image();
afM05ContactArt.src='data:image/webp;base64,"""+base64.b64encode(a).decode()+"""';
function afM05WindContact(f,p,c){
  const im=afM05ContactArt;
  if(!im.complete||im.naturalWidth!==608||im.naturalHeight!==76)return false;
  const age=p*f.life,span=.30;
  if(age>=span)return true;
  const i=Math.min(7,Math.floor(Math.max(0,age/span)*8));
  const w=Math.max(25,Math.min(52,c.px*1.18));
  ctx.save();
  try{
    ctx.translate(c.x,c.y-c.px*.46);
    if(f.team==='enemy')ctx.scale(-1,1);
    ctx.drawImage(im,i*76,0,76,76,-w*.465,-w*.53,w,w);
  }finally{ctx.restore();}
  return true;
}
AF285_VFX.lib=function(f,p){"""
assert s.count(old)==1;s=s.replace(old,new,1)
x="  if(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'&&afM04Land(f,p,c))return;"
y=x+"\n  if(f.card==='afn_alize_bicakli'&&name==='fx_ice_slash'&&afM05WindContact(f,p,c))return;"
assert s.count(x)==1;s=s.replace(x,y,1)
assert s.replace(y,x,1).replace(new,old,1).encode()==s0
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
