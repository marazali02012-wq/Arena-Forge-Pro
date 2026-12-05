from pathlib import Path
import sys,hashlib,base64
src,dst=map(Path,sys.argv[1:]);raw=src.read_bytes(); s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='5199f391ec4680826ec9448a3ee37291b34a2d3d2672dadae1505aa59551c0c2'
asset=Path(__file__).with_name('slow-frost.webp').read_bytes()
assert asset.startswith(b'RIFF') and asset[8:12]==b'WEBP' and len(asset)<11000
a='function af327DrawFx(){'
b="""// Slow status only: painted frost crystal, not the shared effect for frozen/stun.
const afSlowFrostPaint=new Image();
afSlowFrostPaint.src='data:image/webp;base64,"""+base64.b64encode(asset).decode()+"""';
function afSlowFrostCue(u,v,now){
  const left=u.slowUntil-now;
  if(!(left>0)||!afSlowFrostPaint.complete||!afSlowFrostPaint.naturalWidth)return false;
  const h=Math.max(8,Math.min(19,v.px*.31)),w=h*afSlowFrostPaint.naturalWidth/afSlowFrostPaint.naturalHeight;
  const x=v.x+(u.team==='ally'?-1:1)*v.px*.35,y=v.y+1;
  ctx.save();
  try{
    ctx.globalAlpha=(.88+.08*Math.sin(now*5))*Math.min(1,left/.2);
    ctx.drawImage(afSlowFrostPaint,x-w*.5,y-h,w,h);
  }finally{ctx.restore();}
  return true;
}
function af327DrawFx(){"""
c="  if((u.slowUntil||0)>now)af327Ring(cx,v.y+1,v.px*.36,v.px*.11,'#9fe9ff',.75,1.6);"
e="  if((u.slowUntil||0)>now&&!afSlowFrostCue(u,v,now))af327Ring(cx,v.y+1,v.px*.36,v.px*.11,'#9fe9ff',.75,1.6);"
assert s.count(a)==s.count(c)==1
s=s.replace(a,b,1).replace(c,e,1)
assert s.replace(e,c,1).replace(b,a,1).encode()==raw
dst.write_bytes(s.encode());print(hashlib.sha256(dst.read_bytes()).hexdigest())
