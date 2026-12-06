import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
b=a.src.read_bytes();base='926703f0aea1585374a4aa6eefd53a2a5c419db706ddb184f073802b0c8bcbc8';target='24556aa06f2c5f1efa409bc0c0af134502bb6ed3034fd75c56bd17b09cec5e2a'
h=lambda p:hashlib.sha256(p).hexdigest()
assert h(b)==(target if a.reverse else base)
s=b.decode()
def edit(i,j):
 global s
 if a.reverse:i,j=j,i
 assert s.count(i)==1,(i[:80],s.count(i))
 s=s.replace(i,j)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('fracture3d.js').read_text()+'\n'+m)
m=" if(sp.id==='no_slow'&&!ev.fizzled)afV310FrostCast(ev);"
edit(m,m+"\n if(sp.id==='no_blink'&&!ev.fizzled)afV310FractureNote(ev);")
edit("afV310Needles.length=0;","afV310Needles.length=0;afV310Fractures.length=0;")
edit("afV310NeedleDraw(now);","afV310NeedleDraw(now);\n afV310FractureDraw(now);")
edit(' uniform vec3 uNeedle;',' uniform vec3 uNeedle;\n uniform vec3 uFracture;')
edit("'Quake','Needle']", "'Quake','Needle','Fracture']")
edit('if(aKind<-29.){','if(aKind<-29.&&aKind>-33.){')
edit('if(vKind<-29.){','if(vKind<-29.&&vKind>-33.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-33.){
   float t=uFracture.y,plate=step(35.,-aKind),sky=p.z*uFracture.x*(1.-plate);
   q=uCenter+vec2((p.x+sky*.21*uFracture.z)*uScale.x,p.y*uScale.y-sky*uScale.z);
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-33.){
   float face=smoothstep(33.4,34.6,-vKind),ground=step(35.,-vKind);
   vec3 deep=mix(vec3(.10,.38,.63),vec3(.47,.84,.98),.17+.66*key+.15*spec);
   vec3 tip=mix(vec3(.42,.81,.96),vec3(.92,1.,1.),.30+.50*key+.18*spec);
   base=mix(mix(deep,tip,face),vec3(.47,.82,1.),ground);
   a=mix(.77+.19*face,.19+.1*face,ground);
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
