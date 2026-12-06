import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
base='88321c763aceca9598cc85d96a840519fe2af3692f9674a924c6fd5e6a149a6a';target='295b90cd4e2bae6f99277f355b962ca9a2cf14905d183e6b964233c0b0a7546a'
h=lambda b:hashlib.sha256(b).hexdigest()
b=a.src.read_bytes();assert h(b)==(target if a.reverse else base);s=b.decode()
def edit(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==1,(x[:120],s.count(x))
 s=s.replace(x,y)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('might3d.js').read_text()+'\n'+m)
m="f.growUntil=Math.max(f.growUntil||0,elapsed+o.dur);afV310RealEmberClear(f);"
edit(m,m+"if(sp.id==='al_dark')afV310MightNote(f,o.dur);")
edit('afV310ObeliskSeq=0;\n  af285Fx', 'afV310ObeliskSeq=0;afV310MightOwn=new WeakMap();\n  af285Fx')
edit("afV310ObeliskDraw(now);","afV310ObeliskDraw(now);\n afV310MightDraw(now);")
edit(' uniform vec3 uObelisk;',' uniform vec3 uObelisk;\n uniform vec3 uMight;')
edit("'EternalSeal','Obelisk']", "'EternalSeal','Obelisk','Might']")
edit('if(aKind<-45.){','if(aKind<-45.&&aKind>-50.){')
edit('if(vKind<-45.){','if(vKind<-45.&&vKind>-50.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-50.){
   float t=uMight.x,hot=uMight.y,bit=step(52.,-aKind)*(1.-step(53.,-aKind));
   float live=smoothstep(0.,.21,t),yaw=.24*sin(t*2.1)+uMight.z*.12;
   vec2 xy=mat2(cos(yaw),sin(yaw),-sin(yaw),cos(yaw))*p.xy;
   float z=p.z*(.30+.70*live)+bit*(.095*sin(t*5.+p.x*3.)+.28*hot);
   q=uCenter+vec2(xy.x*uScale.x*(1.+.24*hot)+.16*xy.y*uScale.y,xy.y*uScale.y-z*uScale.z);
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-50.){
   float jade=step(51.,-vKind)*(1.-step(52.,-vKind)),baseGlyph=step(53.,-vKind);
   vec3 shell=mix(vec3(.165,.061,.275),vec3(.84,.41,.97),.36+.43*key+.18*rim);
   vec3 edge=mix(vec3(.16,.62,.49),vec3(.77,1.,.59),.48+.36*key);
   base=mix(shell,edge,max(jade,baseGlyph*.77));
   a=mix(.96,.68,baseGlyph);
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
