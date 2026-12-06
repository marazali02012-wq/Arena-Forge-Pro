import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
b=a.src.read_bytes();base='24556aa06f2c5f1efa409bc0c0af134502bb6ed3034fd75c56bd17b09cec5e2a';target='62762507f8fb22d6883dfb6d48cfb00f723ea5b3855e77f73ee5e6b94a2c256e'
h=lambda p:hashlib.sha256(p).hexdigest()
assert h(b)==(target if a.reverse else base)
s=b.decode()
def edit(i,j):
 global s
 if a.reverse:i,j=j,i
 assert s.count(i)==1,(i[:80],s.count(i))
 s=s.replace(i,j)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('wall3d.js').read_text()+'\n'+m)
m="u._af327BuffColor=sp.c;(side.barriers=side.barriers||[]).push(u);"
edit(m,m+"if(sp.id==='no_rewind')afV310WallAdd(u,0);")
m="if(b._boom&&!b._expired&&!b._boomed){b._boomed=1;"
edit(m,m+"afV310WallAdd(b,1);")
m="u.killedBy=null;u._expired=1;af327Fx({kind:'blink'"
edit(m,"u.killedBy=null;u._expired=1;afV310WallAdd(u,2);af327Fx({kind:'blink'")
edit("afV310Fractures.length=0;","afV310Fractures.length=0;afV310WallFx.length=0;afV310WallOwned=new WeakMap();afV310WallSeq=0;")
edit("afV310FractureDraw(now);","afV310FractureDraw(now);\n afV310WallDraw(now);")
edit(' uniform vec3 uFracture;',' uniform vec3 uFracture;\n uniform vec3 uFrozenWall;')
edit("'Needle','Fracture']", "'Needle','Fracture','FrozenWall']")
edit('if(aKind<-33.){','if(aKind<-33.&&aKind>-37.){')
edit('if(vKind<-33.){','if(vKind<-33.&&vKind>-37.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-37.){
   float t=uFrozenWall.x,mode=uFrozenWall.y,fleck=step(39.0,-aKind);
   float lift=mode<.5?min(1.,.18+t*5.):max(.03,1.-1.38*t);
   vec3 p2=p;
   if(mode>.5&&mode<1.5)p2=vec3(p.x*(1.+t*fleck*2.0),p.y*(1.+t),p.z*lift+fleck*.95*sin(3.14*t));
   else if(mode>=1.5)p2=vec3(p.x*(1.+t*.29),p.y*(1.+t*.26),p.z*lift);
   else p2=vec3(p.x,p.y,p.z*lift*(1.+fleck*t*.39));
   q=uCenter+vec2(p2.x*uScale.x+.19*p2.y*uScale.y,p2.y*uScale.y-p2.z*uScale.z);
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-37.){
   float edge=smoothstep(37.6,38.65,-vKind),fleck=step(39.,-vKind);
   vec3 glaze=mix(vec3(.06,.42,.67),vec3(.52,.94,1.),.21+.54*key+.19*rim);
   vec3 cap=mix(vec3(.43,.79,.92),vec3(.95,1.,1.),.29+.57*key);
   base=mix(glaze,cap,max(edge,fleck*.84));
   a=mix(.73,.96,max(edge,fleck));
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
