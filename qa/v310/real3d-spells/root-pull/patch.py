import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
blob=a.src.read_bytes();old='b5cc99a6b0653c29a0a77433f1a0d3b749192448403882eaf96332433baefd97';new='03487fec8f2eccf7dba7d20c5d8eaed5638a50147648a2f1d38dcc5310915c2e'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(blob)==(new if a.reverse else old)
s=blob.decode()
def edit(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==1,(x[:140],s.count(x))
 s=s.replace(x,y,1)
mark='// Only Canvas primitives actually hidden'
edit(mark,Path(__file__).with_name('pull3d.js').read_text()+'\n'+mark)
edit('function afV310RealSpellsBegin(){afV310BondCount=0;','function afV310RealSpellsBegin(){afV310PullCount=0;afV310BondCount=0;')
edit("else if(o.k==='pull'){for(const e of foes)if(e.hp>0&&!e.isBarrier)e.x=ev.x+(e.x-ev.x)*.25;}", "else if(o.k==='pull'){for(const e of foes)if(e.hp>0&&!e.isBarrier){const from=e.x;e.x=ev.x+(e.x-ev.x)*.25;if(sp.id==='te_roots')afV310PullRecord(ev,e,from);}}")
edit("  let thornHere=false;", "  if(k==='vortex'&&f.ev?.sp?.id==='te_roots'&&f.ev.done&&!f.ev.fizzled)afV310PullDraw(f.ev,now);\n  let thornHere=false;")
edit('||aKind<-16.5){','||(aKind<-16.5&&aKind>-19.5)){')
edit('if(vKind<-16.5){','if(vKind<-16.5&&vKind>-19.5){')
edit(' uniform vec3 uThornArc;',' uniform vec3 uThornArc;\n uniform vec3 uPullArc;')
edit("'CycloneClip','ThornArc']", "'CycloneClip','ThornArc','PullArc']")
mark='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(mark,"""  if(aKind<-19.5){
   float t=uPullArc.z,m=clamp(1.0-2.0*abs(p.x),0.0,1.0);
   q=uCenter+vec2(p.x*uPullArc.x,p.x*uPullArc.y+p.y*uScale.y-(p.z+.19*m*sin(3.14*t))*uScale.z);
  }
"""+mark)
mark='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(mark,"""  if(vKind<-19.5){
   float sap=smoothstep(20.29,21.23,-vKind);
   vec3 bark=mix(vec3(.38,.24,.096),vec3(.98,.78,.41),.36+.51*key+.13*rim);
   vec3 emerald=mix(vec3(.17,.60,.22),vec3(.88,1.,.56),.35+.47*key+.18*spec);
   base=mix(bark,emerald,sap);
   a=mix(.92,.99,sap);
  }
"""+mark)
out=s.encode()
if a.reverse or new!='PENDING':assert sha(out)==(old if a.reverse else new)
a.dst.write_bytes(out);print(sha(out))
