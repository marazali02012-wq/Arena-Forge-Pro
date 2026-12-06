import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
base='295b90cd4e2bae6f99277f355b962ca9a2cf14905d183e6b964233c0b0a7546a';target='c926aee8821eb36f83854604bac221db91039668ee5ae062b5c843c31855fb5f'
h=lambda b:hashlib.sha256(b).hexdigest()
b=a.src.read_bytes();assert h(b)==(target if a.reverse else base);s=b.decode()
def edit(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==1,(x[:120],s.count(x))
 s=s.replace(x,y)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('eagle3d.js').read_text()+'\n'+m)
m=' side.events.push(ev);\n af327Fx({kind:sp.vfx,lane,x0:sx'
edit(m,m.replace('\n','\n afV310EagleStart(ev);\n',1))
m="ev.x=cx;try{af327Fx({kind:'blink',lane,x0:cx,life:.5,color:sp.c});}catch(_){}"
edit(m,m+"afV310EagleHit(ev,cx,o.zone);")
edit('afV310MightOwn=new WeakMap();\n  af285Fx','afV310MightOwn=new WeakMap();afV310Eagles.length=0;\n  af285Fx')
edit('afV310MightDraw(now);','afV310MightDraw(now);\n afV310EagleDraw(now);')
edit(' uniform vec3 uMight;',' uniform vec3 uMight;\n uniform vec3 uEagle;')
edit("'Obelisk','Might']","'Obelisk','Might','Eagle']")
edit('if(aKind<-50.){','if(aKind<-50.&&aKind>-54.){')
edit('if(vKind<-50.){','if(vKind<-50.&&vKind>-54.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-54.){
   float t=uEagle.x,mode=uEagle.y;
   float flap=(.44*sin(t*19.0))*abs(aPosition.y);
   if(mode<.5){
    vNormal=normalize(vNormal+vec3(.04*flap,-sign(p.y)*flap,0.));
    q=uCenter+vec2(p.x*uScale.x+.23*p.y*uScale.y,p.y*uScale.y-(p.z+flap)*uScale.z);
   }else{
    float outwards=mode<1.5?.38+1.40*t:1.+.06*sin(t*5.6);
    float z=p.z*(mode<1.5?max(.035,1.25-t):1.);
    q=uCenter+vec2(p.x*uScale.x*outwards+.16*p.y*uScale.y,p.y*uScale.y*outwards-z*uScale.z);
   }
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-54.){
   float light=clamp(.33+.45*key+.33*rim,0.,1.);
   vec3 dark=mix(vec3(.10,.07,.20),vec3(.65,.33,.83),light);
   vec3 pale=mix(vec3(.38,.17,.64),vec3(.93,.78,1.),light);
   vec3 gold=mix(vec3(.53,.25,.17),vec3(1.,.83,.56),light);
   base=mix(dark,pale,smoothstep(55.05,55.6,-vKind));
   if(vKind<-55.5&&vKind>-55.95)base=gold;
   if(vKind<-56.8)base=mix(pale,gold,.50);
   a=vKind<-56.?.78:.98;
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
