import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
b=a.src.read_bytes();base='599065ebe3ea1c3be77f6ad351ca2f721c113ff8567480e0c0961ed014f95e43';target='7bf01feff58c7142bcec887a69f28f6ca32942390ae946e87ec5ed262763237d'
h=lambda p:hashlib.sha256(p).hexdigest()
assert h(b)==(target if a.reverse else base)
s=b.decode()
def edit(i,j):
 global s
 if a.reverse:i,j=j,i
 assert s.count(i)==1,(i[:80],s.count(i))
 s=s.replace(i,j)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('frost3d.js').read_text()+'\n'+m)
m="else af334Op(o,{ev,side,sp,dm,sm,cc,lane,team,foe,me,opt,foes,allies,ahead,foePortal,ownPortal,single});\n }\n}"
edit(m,m[:-1]+" if(sp.id==='no_slow'&&!ev.fizzled)afV310FrostCast(ev);\n}")
edit("afV310QuakeQueue.length=0;","afV310QuakeQueue.length=0;afV310FrostWaves.length=0;")
edit("afV310QuakeDraw(now);","afV310QuakeDraw(now);\n afV310FrostDraw(now);")
edit('if(aKind<-24.){','if(aKind<-24.&&aKind>-27.){')
edit('if(vKind<-24.){','if(vKind<-24.&&vKind>-27.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-27.){
   q=uCenter+vec2(p.x*uScale.x+p.y*uScale.y*.19,p.y*uScale.y*.66-p.z*uScale.z);
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-27.){
   float ice=smoothstep(28.19,28.6,-vKind),core=.24+.63*key+.12*rim;
   vec3 mist=mix(vec3(.045,.21,.41),vec3(.71,.97,1.),pow(core,1.17));
   vec3 glass=mix(vec3(.075,.38,.71),vec3(.95,1.,1.),.24+.52*key+.18*spec);
   base=mix(mist,glass,ice);
   float taper=.37+.63*smoothstep(.02,.32,.50-abs(vLocal.x));
   a=mix((.24+.53*core)*taper,.83+.13*key,ice);
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
