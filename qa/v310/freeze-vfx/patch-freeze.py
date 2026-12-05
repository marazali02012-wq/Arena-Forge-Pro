from pathlib import Path
import base64,hashlib,re,sys
p,q=map(Path,sys.argv[1:]); original=p.read_bytes();s=original.decode()
assert hashlib.sha256(original).hexdigest()=='41926fad6c64f0a6ef54f20f8c533fdee3d766c8820bf111b821651f5113e2bc'
asset=Path(__file__).with_name('freeze-crystals.webp').read_bytes()
assert asset[:4]==b'RIFF' and asset[8:12]==b'WEBP' and len(asset)<11000
anchor='function af332DrawFxExtra(){'
block="""// Faceted battlefield ice. Timers and target rules remain owned by the spell/raid.
const afFreezeCrystals=new Image();
afFreezeCrystals.src='data:image/webp;base64,"""+base64.b64encode(asset).decode()+"""';
const afFreezePresentation=new WeakMap();
function afFreezePaint(u,v,now){
  // Raid's dedicated 8-frame scroll atlas has its own visual pass.
  if(gameMode==='boss'&&u._afprRaidVfxFreeze)return false;
  const im=afFreezeCrystals;
  if(!im.complete||!im.naturalWidth||!im.naturalHeight)return false;
  let appearance=afFreezePresentation.get(u);
  if(!appearance||now<appearance.at||now>=appearance.end){
    appearance={at:now,end:u.frozenUntil};afFreezePresentation.set(u,appearance);
  }else appearance.end=u.frozenUntil;
  const age=Math.max(0,now-appearance.at),left=u.frozenUntil-now;
  const lift=Math.min(1,age/.16),pop=1-(1-lift)**3,exit=Math.min(1,left/.18);
  const h=Math.min(38,Math.max(12,Math.min(v.top*.54,v.px*.94)));
  const w=Math.min(48,v.px*1.10,h*im.naturalWidth/im.naturalHeight);
  const artH=w*im.naturalHeight/im.naturalWidth,sh=artH*(.55+.45*pop),sw=w*(.84+.16*pop);
  const opacity=ctx.globalAlpha;
  ctx.globalAlpha=opacity*(.73+.24*pop)*(.57+.43*exit);
  try{ctx.drawImage(im,v.x-sw/2,v.y+2-sh,sw,sh);}
  finally{ctx.globalAlpha=opacity;}
  return true;
}
"""
guard='if((u.frozenUntil||0)>now){ctx.save();ctx.globalAlpha=.55;'
replacement='if((u.frozenUntil||0)>now&&!afFreezePaint(u,v,now)){ctx.save();ctx.globalAlpha=.55;'
assert s.count(anchor)==s.count(guard)==1
r=s.replace(anchor,block+anchor).replace(guard,replacement)
assert r.replace(block,'',1).replace(replacement,guard,1).encode()==original
q.write_bytes(r.encode())
print(hashlib.sha256(r.encode()).hexdigest())
