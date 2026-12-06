import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
base='737b5a9ff8e3c6cebe8a35cf9cbc15366e1ff7dd295e54dd8522fde7af7f37fe';target='98790543609267e94e9042f894effc8a4407f9ad64eb30e660453581eed84b9b'
h=lambda b:hashlib.sha256(b).hexdigest()
b=a.src.read_bytes();assert h(b)==(target if a.reverse else base);s=b.decode()
def edit(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==1,(x[:120],s.count(x))
 s=s.replace(x,y)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('echo3d.js').read_text()+'\n'+m)
m="if(o.k==='echo'){side.echo={n:o.n,hp:o.hp*sm,atk:o.atk};return true;}"
edit(m,m.replace('return true;','afV310EchoReady(side,ev,side.echo);return true;'))
m="const u=af332Summon(s,type,l,20,e.hp,e.atk,0);if(u){u.isEcho=1;u._af327BuffColor='#a6ff9c';}"
edit(m,m[:-1]+"afV310EchoBirth(s,e,u);}")
edit('afV310Horns.length=0;','afV310Horns.length=0;afV310EchoVfx.length=0;')
edit('afV310HornDraw(now);','afV310HornDraw(now);\n afV310EchoDraw(now);')
edit(' uniform vec4 uHorn;',' uniform vec4 uHorn;\n uniform vec3 uEchoGate;')
edit("'Might','Eagle','Horn']","'Might','Eagle','Horn','EchoGate']")
edit('if(aKind<-58.){','if(aKind<-58.&&aKind>-63.){')
edit('if(vKind<-58.){','if(vKind<-58.&&vKind>-63.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-63.){
   float t=uEchoGate.x,mode=uEchoGate.y,bit=step(67.,-aKind);
   float turn=(mode<.5?t*1.6:.42*sin(t*4.4))*uEchoGate.z;
   vec2 xy=mat2(cos(turn),sin(turn),-sin(turn),cos(turn))*p.xy;
   float spread=mode<.5?.75+.30*t:1.+.34*t*t;
   float lift=mode<.5?1.+.34*t:(.24+.76*smoothstep(0.,.25,t))*(1.-.39*t);
   float z=p.z*lift+bit*(.30*sin(t*3.14));
   q=uCenter+vec2(xy.x*uScale.x*spread+.20*xy.y*uScale.y,xy.y*uScale.y*spread-z*uScale.z);
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-63.){
   float sheen=clamp(.28+.39*key+.26*rim+.16*spec,0.,1.),mint=step(64.0,-vKind)*(1.-step(65.,-vKind));
   vec3 shale=mix(vec3(.115,.074,.20),vec3(.60,.32,.75),sheen);
   vec3 facet=mix(vec3(.34,.18,.52),vec3(.88,.67,.99),sheen);
   vec3 ignite=mix(vec3(.10,.58,.39),vec3(.72,1.,.76),sheen);
   base=mix(shale,facet,smoothstep(65.2,66.6,-vKind));
   base=mix(base,ignite,max(mint,step(67.1,-vKind)*.7));
   a=mix(.96,.78,step(67.,-vKind));
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
