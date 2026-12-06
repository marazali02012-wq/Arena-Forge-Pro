import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
b=a.src.read_bytes();base='7bf01feff58c7142bcec887a69f28f6ca32942390ae946e87ec5ed262763237d';target='926703f0aea1585374a4aa6eefd53a2a5c419db706ddb184f073802b0c8bcbc8'
h=lambda p:hashlib.sha256(p).hexdigest()
assert h(b)==(target if a.reverse else base)
s=b.decode()
def edit(i,j):
 global s
 if a.reverse:i,j=j,i
 assert s.count(i)==1,(i[:80],s.count(i))
 s=s.replace(i,j)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('needle3d.js').read_text()+'\n'+m)
m="   if(ev.sp.id!=='no_shield'||(!target&&!portal))return;"
edit(m,m+"\n   afV310NeedleContact(ev,target,portal);")
edit("afV310FrostWaves.length=0;","afV310FrostWaves.length=0;afV310Needles.length=0;")
edit("afV310FrostDraw(now);","afV310FrostDraw(now);\n afV310NeedleDraw(now);")
edit(' uniform vec3 uQuake;',' uniform vec3 uQuake;\n uniform vec3 uNeedle;')
edit("'PullArc','Quake']", "'PullArc','Quake','Needle']")
edit('if(aKind<-27.){','if(aKind<-27.&&aKind>-29.){')
edit('if(vKind<-27.){','if(vKind<-27.&&vKind>-29.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-29.){
   float t=uNeedle.x,shard=step(31.,-aKind),brk=smoothstep(.08,.47,t);
   float x=(p.x-.91*uNeedle.y)*(1.-brk),sx=p.x*(.17+brk*.88);
   q=uCenter+vec2(mix(x,sx,shard)*uScale.x,p.y*uScale.y*(1.0+brk*shard*.84)-p.z*uScale.z-8.0*brk*shard);
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-29.){
   float edge=smoothstep(29.53,30.32,-vKind),shard=step(31.,-vKind);
   vec3 bevel=mix(vec3(.09,.36,.62),vec3(.53,.93,1.),.33+.55*key+.12*spec);
   vec3 face=mix(vec3(.35,.74,.92),vec3(.92,1.,1.),.24+.50*key+.24*spec);
   base=mix(bevel,face,max(edge,.63*shard));
   a=mix(.90,.98,edge);
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
