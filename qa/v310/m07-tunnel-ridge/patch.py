from pathlib import Path
import base64,hashlib,re,sys
src,dst=map(Path,sys.argv[1:])
b=src.read_bytes()
assert hashlib.sha256(b).hexdigest()=='8bbc1dd7dd34af8f4d264dcab561e06551445d1dc047c017b7ac0d410d31b9ab'
s=b.decode()
asset=Path(__file__).with_name('ridge.webp').read_bytes()
assert len(asset)<24000 and asset[:4]==b'RIFF' and asset[8:12]==b'WEBP'
prefix="let af310EarthImage;\nfunction af310EarthTravelCue(u,P){\n  if(u.team!=='ally'||u._afBattleGhost||P.s!==AF285_CAST||(u._af285TunnelUntil||0)<=elapsed)return;"
assert s.count(prefix)==1
i=s.index(prefix);j=s.index('\nconst af310RamCaptionRects',i)
old=s[i:j]
m=re.search(r"af310EarthImage.src='data:image/webp;base64,([^']+)';",old)
assert m and hashlib.sha256(base64.b64decode(m[1])).hexdigest()=='c57f9fff8db5383efd07bc3b4f79abbd7a071cc3ed87330c9c14055ffbf19edc'
fallback=old.split('\n',3)[3][:-2]
new=prefix.replace('let af310EarthImage;','let af310EarthImage,af310EarthRidge;')+"""
  if(!af310EarthRidge){
    af310EarthRidge=new Image();
    af310EarthRidge.decoding='async';
    af310EarthRidge.src='data:image/webp;base64,"""+base64.b64encode(asset).decode()+"""';
  }
  const ridge=af310EarthRidge;
  if(ridge.complete&&ridge.naturalWidth===768&&ridge.naturalHeight===54){
    const p=Math.max(0,Math.min(1,P.p)),frame=Math.min(7,Math.floor(p*8));
    const at=af285At(u.lane,u.x),dir=u.facingDir===-1?-1:1;
    const w=at.px*1.76,h=w*54/96;
    ctx.save();
    try{
      ctx.globalAlpha*=.98*Math.min(1,.46+p*6,(1-p)*5);
      ctx.translate(at.x-dir*at.px*.10,at.y+2);
      if(dir<0)ctx.scale(-1,1);
      ctx.drawImage(ridge,frame*96,0,96,54,-w*.56,-h*.68,w,h);
    }finally{ctx.restore();}
    return;
  }
"""+fallback+"\n}"
v=s[:i]+new+s[j:]
assert v.replace(new,old,1).encode()==b
with dst.open('xb') as f:f.write(v.encode())
print(hashlib.sha256(v.encode()).hexdigest())
