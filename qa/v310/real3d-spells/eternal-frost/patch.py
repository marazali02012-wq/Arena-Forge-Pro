import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
b=a.src.read_bytes();base='62762507f8fb22d6883dfb6d48cfb00f723ea5b3855e77f73ee5e6b94a2c256e';target='55f99a821d576feffd46d23b4c159e9a6dc89e6defbd71599fdaf4acd59b01b6'
h=lambda p:hashlib.sha256(p).hexdigest()
assert h(b)==(target if a.reverse else base)
s=b.decode()
def edit(i,j):
 global s
 if a.reverse:i,j=j,i
 assert s.count(i)==1,(i[:80],s.count(i))
 s=s.replace(i,j)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('seal3d.js').read_text()+'\n'+m)
m="else if(o.k==='freeze'){for(const e of foes)if(e.hp>0){e.stunUntil=Math.max(e.stunUntil||0,elapsed+o.dur*cc);e.frozenUntil=Math.max(e.frozenUntil||0,elapsed+o.dur*cc);}}"
edit(m,"else if(o.k==='freeze'){for(const e of foes)if(e.hp>0){const oldFreeze=e.frozenUntil||0;e.stunUntil=Math.max(e.stunUntil||0,elapsed+o.dur*cc);e.frozenUntil=Math.max(oldFreeze,elapsed+o.dur*cc);if(sp.id==='no_seal')afV310SealAdd(e,ev,oldFreeze);}}")
edit('afV310WallOwned=new WeakMap();afV310WallSeq=0;','afV310WallOwned=new WeakMap();afV310WallSeq=0;afV310SealShapes.length=0;')
edit("afV310WallDraw(now);","afV310WallDraw(now);\n afV310SealDraw(now);")
edit(' uniform vec3 uFrozenWall;',' uniform vec3 uFrozenWall;\n uniform vec3 uEternalSeal;')
edit("'Fracture','FrozenWall']", "'Fracture','FrozenWall','EternalSeal']")
edit('if(aKind<-37.){','if(aKind<-37.&&aKind>-41.){')
edit('if(vKind<-37.){','if(vKind<-37.&&vKind>-41.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-41.){
   float t=uEternalSeal.x,mode=uEternalSeal.y,piece=step(43.,-aKind);
   float grow=min(1.,.27+t*5.),spread=1.+mode*t*(.35+piece*.66);
   float z=p.z*mix(grow,1.-t*.68,mode)+mode*piece*.24*sin(3.14159*t);
   q=uCenter+vec2(p.x*uScale.x*spread+.20*p.y*uScale.y,p.y*uScale.y*spread-z*uScale.z);
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-41.){
   float edge=smoothstep(41.36,42.28,-vKind),fleck=step(43.,-vKind);
   vec3 deep=mix(vec3(.08,.38,.61),vec3(.43,.87,1.),.23+.54*key+.22*rim);
   vec3 jewel=mix(vec3(.45,.80,1.),vec3(.88,.98,1.),.46+.33*key+.17*spec);
   base=mix(deep,jewel,max(edge,.62*fleck));
   a=mix(.52,.96,max(edge,.85*fleck));
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
