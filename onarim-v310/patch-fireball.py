#!/usr/bin/env python3
"""v310: Ruul Kızıl Kuyruk only, visual-only; original fallback intact."""
import base64, hashlib, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
path=Path(sys.argv[1]) if len(sys.argv)>1 else root/'app/src/main/assets/www/index.html'
asset=Path(__file__).resolve().parent/'assets/fireball.webp'
b=asset.read_bytes()
assert hashlib.sha256(b).hexdigest()=='c494689dc634980df12f32dbe5d7ef5c61ea82d6c883bbfa10d16c27d369566e','unexpected fireball asset'
data=path.read_bytes()
if b'/* AF310_FIREBALL_VISUAL */' in data:
    print('already applied');sys.exit(0)
helper='''/* AF310_FIREBALL_VISUAL */
 const af310FireballImage=new Image();
 af310FireballImage.decoding='async';
 af310FireballImage.src='data:image/webp;base64,__DATA__';
 function verticalFireball(f,now){
   const ev=f?.ev;
   if(f.kind!=='meteor'||ev?.sp?.id!=='ru_lava'||ev.fizzled||af310FireballImage.naturalWidth!==768||af310FireballImage.naturalHeight!==768)return false;
   const pre=now<ev.t1;
   if(!pre&&!ev.done)return false;
   const duration=pre?Math.max(.01,ev.t1-f.t0):Math.max(.01,f.life-(ev.t1-f.t0));
   const p=Math.max(0,Math.min(1,(now-(pre?f.t0:ev.t1))/duration));
   const frame=(pre?0:8)+Math.min(7,Math.floor(p*8));
   const [x,y]=af327EvCenter(f),px=af320PxFor('hero',ev.lane,1)||40,rr=(f.r||.1)*W*.84;
   const size=Math.max(px*1.8,Math.min(rr*2,H*.62));
   const extra=pre?Math.max(0,y-H*.05-size*.76)*(1-p*p):0;
   ctx.save();
   ctx.globalCompositeOperation='source-over';
   ctx.drawImage(af310FireballImage,(frame%4)*192,Math.floor(frame/4)*192,192,192,x-size/2,y-size*.94-extra,size,size);
   ctx.restore();
   if(pre)af327Ring(x,y+1,rr,rr*.26,f.color,.24+.34*p,1.5);
   return true;
 }
 /* AF310_FIREBALL_END */
'''.replace('__DATA__',base64.b64encode(b).decode('ascii')).encode()
changes=[(b' function travel(f,progress){',helper+b' function travel(f,progress){'),(b'return {hit,death,portal,spell,shot,power,draw,clear,stats,travel,resolved,pulse,spear,portalShield,barrier,ready:',b'return {hit,death,portal,spell,shot,power,draw,clear,stats,travel,resolved,pulse,spear,portalShield,barrier,verticalFireball,ready:'),(b'  if(f.ev&&now>=f.ev.t1&&(f.ev.fizzled||AFX.resolved(f)))continue;',b'  if(k===\'meteor\'&&AFX.verticalFireball(f,now))continue;\n  if(f.ev&&now>=f.ev.t1&&(f.ev.fizzled||AFX.resolved(f)))continue;')]
for old,new in changes:
    if data.count(old)!=1:raise SystemExit('unexpected anchor '+str(old[:80]))
    data=data.replace(old,new,1)
path.write_bytes(data)
print('v310 Ruul visual applied; no damage or gameplay data altered')
