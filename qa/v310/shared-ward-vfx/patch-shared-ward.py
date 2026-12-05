from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);s0=p.read_bytes();s=s0.decode()
assert hashlib.sha256(s0).hexdigest()=='6ef746abd4820b6129a7372b1780697c899a4b02a5b6a82ab3288bef4efa640f'
asset=Path(__file__).with_name('ordinary-ward.webp').read_bytes()
assert asset[0:4]==b'RIFF' and asset[8:12]==b'WEBP' and len(asset)<10000
a='function af327DrawFx(){'
b="""// Unit absorb, not portal/immune. M02 retains its own shield artwork.
const afOrdinaryWardPaint=new Image();
afOrdinaryWardPaint.src='data:image/webp;base64,"""+base64.b64encode(asset).decode()+"""';
function afOrdinaryUnitWard(u,v,now){
  const left=u.absorbUntil-now,im=afOrdinaryWardPaint;
  if(!(left>0)||!im.complete||!im.naturalWidth)return false;
  const dir=u.team==='ally'?1:-1,h=Math.max(9,Math.min(25,v.px*.35)),w=h*im.naturalWidth/im.naturalHeight;
  ctx.save();
  try{
    ctx.translate(v.x+dir*v.px*.46,v.y-v.top*.37);
    ctx.scale(dir,1);
    ctx.globalAlpha=(.88+.06*Math.sin(now*5))*Math.min(1,left/.24);
    ctx.drawImage(im,-w*.45,-h*.55,w,h);
  }finally{ctx.restore();}
  return true;
}
function af327DrawFx(){"""
x="if((u.absorb||0)>0&&(u.absorbUntil||0)>now&&!afM02DrawWard(u,v,now))"
y="if((u.absorb||0)>0&&(u.absorbUntil||0)>now&&!afM02DrawWard(u,v,now)&&!afOrdinaryUnitWard(u,v,now))"
assert s.count(a)==1 and s.count(x)==1
s=s.replace(a,b,1).replace(x,y,1);assert s.replace(y,x,1).replace(b,a,1).encode()==s0
q.write_bytes(s.encode())
print(hashlib.sha256(q.read_bytes()).hexdigest(),len(asset))
