import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
b=a.src.read_bytes();base='03487fec8f2eccf7dba7d20c5d8eaed5638a50147648a2f1d38dcc5310915c2e';target='599065ebe3ea1c3be77f6ad351ca2f721c113ff8567480e0c0961ed014f95e43'
h=lambda p:hashlib.sha256(p).hexdigest()
assert h(b)==(target if a.reverse else base)
s=b.decode()
def edit(i,j):
 global s
 if a.reverse:i,j=j,i
 assert s.count(i)==1,(i[:80],s.count(i))
 s=s.replace(i,j)
m='// Only Canvas primitives actually hidden'
edit(m,Path(__file__).with_name('quake3d.js').read_text()+'\n'+m)
m="   if(ev.sp.id!=='te_fury')return;"
edit(m,m+'\n   afV310QuakePulse(ev);')
m="function af285ResetBattleEffects(){"
edit(m,m+"\n  afV310QuakeQueue.length=0;")
m="function af327DrawFx(){\n const s=af327S;if(!s)return;const now=elapsed,px=af320PxFor('hero',1,1);"
edit(m,m+"\n afV310QuakeDraw(now);")
edit(' uniform vec3 uPullArc;',' uniform vec3 uPullArc;\n uniform vec3 uQuake;')
edit("'ThornArc','PullArc']", "'ThornArc','PullArc','Quake']")
edit('if(aKind<-19.5){','if(aKind<-19.5&&aKind>-24.){')
edit('if(vKind<-19.5){','if(vKind<-19.5&&vKind>-24.){')
m='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(m,"""  if(aKind<-24.){
   float crack=smoothstep(25.2,26.1,-aKind),z=(p.z+(.16+.13*clamp(abs(p.x)*2.,0.,1.))*uQuake.x);
   q=uCenter+vec2((p.x+.06*p.z*uQuake.z)*uScale.x,p.y*uScale.y-z*uScale.z*mix(uQuake.x,1.,crack));
  }
"""+m)
m='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(m,"""  if(vKind<-24.){
   float seam=smoothstep(25.0,26.27,-vKind),wood=.34+.50*key+.16*rim;
   vec3 cliff=mix(vec3(.095,.075,.055),vec3(.76,.63,.38),wood);
   vec3 glow=mix(vec3(.51,.69,.13),vec3(1.,.94,.42),.62+.28*key);
   base=mix(cliff,glow,seam);
   a=mix(.95,.97,seam);
  }
"""+m)
b=s.encode()
if a.reverse or target!='PENDING':assert h(b)==(base if a.reverse else target)
a.dst.write_bytes(b);print(h(b))
