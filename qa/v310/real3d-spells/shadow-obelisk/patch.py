import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
b=a.src.read_bytes();base='55f99a821d576feffd46d23b4c159e9a6dc89e6defbd71599fdaf4acd59b01b6';target='88321c763aceca9598cc85d96a840519fe2af3692f9674a924c6fd5e6a149a6a'
h=lambda p:hashlib.sha256(p).hexdigest()
assert h(b)==(target if a.reverse else base)
s=b.decode()
def edit(i,j):
 global s
 if a.reverse:i,j=j,i
 assert s.count(i)==1,(i[:80],s.count(i))
 s=s.replace(i,j)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('obelisk3d.js').read_text()+'\n'+m)
m="if(sp.id==='no_rewind')afV310WallAdd(u,0);"
edit(m,m+"if(sp.id==='al_clone')afV310ObeliskNote(u,false);")
m="if(b.hp>0&&units.includes(b))return true;"
edit(m,m+"\n     if(b.hp<=0&&!b._expired)afV310ObeliskNote(b,true);")
edit("afV310SealShapes.length=0;","afV310SealShapes.length=0;afV310ObeliskMarks.length=0;afV310ObeliskIds=new WeakMap();afV310ObeliskSeq=0;")
edit("afV310SealDraw(now);","afV310SealDraw(now);\n afV310ObeliskDraw(now);")
edit(' uniform vec3 uEternalSeal;',' uniform vec3 uEternalSeal;\n uniform vec3 uObelisk;')
edit("'FrozenWall','EternalSeal']", "'FrozenWall','EternalSeal','Obelisk']")
edit('if(aKind<-41.){','if(aKind<-41.&&aKind>-45.){')
edit('if(vKind<-41.){','if(vKind<-41.&&vKind>-45.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-45.){
   float t=uObelisk.x,phase=uObelisk.y,ring=step(47.0,-aKind)*(1.-step(48.0,-aKind)),bit=step(48.,-aKind);
   float live=mix(min(1.,.12+t*5.5),max(.03,1.-t*2.),phase);
   float outwards=1.+phase*t*(.47+bit*.9)+ring*.10*sin(t*9.);
   float z=p.z*mix(live,1.,bit)+bit*phase*.35*sin(t*3.14159);
   q=uCenter+vec2(p.x*uScale.x*outwards+.20*p.y*uScale.y,p.y*uScale.y*outwards-z*uScale.z);
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-45.){
   float hood=smoothstep(45.48,46.68,-vKind),rune=step(47.,-vKind)*(1.-step(48.,-vKind));
   vec3 basalt=mix(vec3(.082,.060,.145),vec3(.43,.35,.61),.34+.52*key+.12*rim);
   vec3 sharp=mix(vec3(.28,.24,.49),vec3(.75,.66,.94),.31+.47*key+.19*spec);
   vec3 ethereal=mix(vec3(.48,.24,.75),vec3(.96,.71,1.),.50+.32*key);
   base=mix(mix(basalt,sharp,hood),ethereal,rune);
   a=mix(.98,.68,rune);
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
