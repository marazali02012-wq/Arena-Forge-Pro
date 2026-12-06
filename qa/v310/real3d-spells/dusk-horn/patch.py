import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
base='c926aee8821eb36f83854604bac221db91039668ee5ae062b5c843c31855fb5f';target='737b5a9ff8e3c6cebe8a35cf9cbc15366e1ff7dd295e54dd8522fde7af7f37fe'
h=lambda b:hashlib.sha256(b).hexdigest()
b=a.src.read_bytes();assert h(b)==(target if a.reverse else base);s=b.decode()
def edit(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==1,(x[:120],s.count(x))
 s=s.replace(x,y)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('horn3d.js').read_text()+'\n'+m)
edit('afV310EagleStart(ev);','afV310EagleStart(ev);afV310HornLaunch(ev);')
m="else if(o.k==='stun'){for(const e of foes)if(e.hp>0)e.stunUntil=Math.max(e.stunUntil||0,elapsed+o.dur*cc);}"
edit(m,"else if(o.k==='stun'){for(const e of foes)if(e.hp>0){const before=e.stunUntil||0;e.stunUntil=Math.max(before,elapsed+o.dur*cc);if(sp.id==='al_drain'&&e.stunUntil>before)afV310HornRecord(ev,e,1,e.x);}}")
m="else if(o.k==='pierceLine'){for(const e of ahead()){af327DealDamage(e,o.a*dm,opt);ev.hits++;}}"
edit(m,"else if(o.k==='pierceLine'){for(const e of ahead()){const absorb=e.absorb||0,dmg=af327DealDamage(e,o.a*dm,opt);if(sp.id==='al_drain'&&(dmg>0||(e.absorb||0)<absorb))afV310HornRecord(ev,e,2,e.x);ev.hits++;}}")
m="const from=e.x;af327Push(e,o.d,team);if(sp.id==='va_storm')afV310RealWindRecord(ev,e,from);"
edit(m,"const from=e.x,ql=sp.id==='al_drain'?af378Pushes.length:0;af327Push(e,o.d,team);if(sp.id==='va_storm')afV310RealWindRecord(ev,e,from);if(sp.id==='al_drain')afV310HornTag(ev,e,from,ql);")
m="if(af378Pushes.length){for(const q of af378Pushes.splice(0))af327Push(q[0],q[1],q[2]);}"
edit(m,"if(af378Pushes.length){for(const q of af378Pushes.splice(0)){const from=q[0]?.x;af327Push(q[0],q[1],q[2]);afV310HornApply(q,from);}}")
edit('afV310Eagles.length=0;','afV310Eagles.length=0;afV310Horns.length=0;')
edit('afV310EagleDraw(now);','afV310EagleDraw(now);\n afV310HornDraw(now);')
edit(' uniform vec3 uEagle;',' uniform vec3 uEagle;\n uniform vec4 uHorn;')
edit("'Obelisk','Might','Eagle']","'Obelisk','Might','Eagle','Horn']")
edit('if(aKind<-54.){','if(aKind<-54.&&aKind>-58.){')
edit('if(vKind<-54.){','if(vKind<-54.&&vKind>-58.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-58.){
   float t=uHorn.x,mode=uHorn.y;
   if(mode<.5){
    float leg=(1.-smoothstep(.06,.47,aPosition.z))*(1.-step(59.0,-aKind));
    float foot=leg*.23*sin(t*35.+sign(aPosition.x)*1.9+sign(aPosition.y)*1.35);
    float rise=leg*.16*max(0.,sin(t*35.+sign(aPosition.x)*1.9+sign(aPosition.y)*1.35))+.06*sin(t*32.);
    q=uCenter+vec2((p.x+foot*uHorn.z)*uScale.x+.16*p.y*uScale.y,p.y*uScale.y-(p.z+rise)*uScale.z);
   }else{
    float sp=mode<1.5?.52+1.2*t:1.;
    q=uCenter+vec2(p.x*uScale.x*sp+(mode<1.5?.21:0.)*p.y*uScale.y,p.y*uScale.y*sp-(p.z+sin(t*3.14)*.34)*uScale.z*(1.-.72*t));
   }
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-58.){
   float L=clamp(.34+.55*key+.22*rim+.10*spec,0.,1.),plate=smoothstep(59.15,59.9,-vKind),horn=step(60.,-vKind),spark=step(61.,-vKind);
   vec3 stone=mix(vec3(.12,.08,.18),vec3(.65,.42,.45),L);
   vec3 rimmed=mix(vec3(.34,.08,.40),vec3(.94,.56,.89),L);
   vec3 gold=mix(vec3(.56,.25,.14),vec3(1.,.91,.64),L);
   base=mix(mix(stone,rimmed,plate),gold,horn);
   if(spark>.5)base=mix(rimmed,gold,step(62.,-vKind)*.66+.28);
   a=mix(.98,.79,spark);
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
