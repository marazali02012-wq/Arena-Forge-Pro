import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
blob=a.src.read_bytes()
old='a489a95a3a6428137880ebc0f2304fe3fa91c35755af910714a2b493b40a58ed';new='7a6b8e836f3595951fd2caa6ede79620fd0789b5e9f9b21fb88415b32af8ec6d'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(blob)==(new if a.reverse else old)
s=blob.decode()
def edit(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==1,(x[:140],s.count(x))
 s=s.replace(x,y,1)
mark='// Only Canvas primitives actually hidden'
edit(mark,Path(__file__).with_name('thorns3d.js').read_text()+'\n'+mark)
edit('function afV310RealSpellsBegin(){afV310VerdantCount=0;', 'function afV310RealSpellsBegin(){afV310ThornCount=0;afV310VerdantCount=0;')
def edit_native(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==(1 if a.reverse else 2)
 before,after=s.rsplit(x,1)
 s=before+y+after
edit_native("    if(nx)af327Fx({kind:'zap',lane,x0:from.x,x1:nx.x,life:.25,color:sp.c,ev});from=nx;}}","    if(nx){const arc={kind:'zap',lane,x0:from.x,x1:nx.x,life:.25,color:sp.c,ev};if(sp.id==='te_thorns'&&i+1<o.n)afV310ThornRecord(arc,from,nx);af327Fx(arc);}from=nx;}}")
edit("af327Zig(x0,y0,x1,y1,col,1-age/f.life,f.t0);continue;}", "const oldArc=()=>af327Zig(x0,y0,x1,y1,col,1-age/f.life,f.t0);if(thornHere)afV310RealHold(oldArc);else oldArc();continue;}")
x="  if(f.ev&&now>=f.ev.t1&&(f.ev.fizzled||AFX.resolved(f)))continue;"
edit(x,"""  let thornHere=false;
  if(k==='zap'&&afV310ThornEdges.has(f)){
   const [x0,y0]=af327Pt(f.lane,f.x0,px*.55),[x1,y1]=af327Pt(f.lane,f.x1,px*.55);
   thornHere=afV310ThornDraw(f,age,px,x0,y0,x1,y1);
  }
"""+x)
edit('if(aKind<-11.9){','if(aKind<-11.9&&aKind>-14.0){')
edit('if(vKind<-11.9){','if(vKind<-11.9&&vKind>-14.0){')
edit(' uniform vec2 uChain;',' uniform vec2 uChain;\n uniform vec3 uThornArc;')
edit("'ChainHue','CycloneClip']", "'ChainHue','CycloneClip','ThornArc']")
pfx='  gl_Position=vec4(q.x/uViewport.x*2.0-1.0'
edit(pfx,"""  if(aKind<-14.0){
   float beat=sin(p.x*29.0+uThornArc.z*19.0);
   float tip=clamp(1.0-2.0*abs(p.x),0.0,1.0);
   float y=p.y+.19*beat*tip,z=p.z+.18*tip*cos(p.x*33.0+uThornArc.z*14.0);
   q=uCenter+vec2(p.x*uThornArc.x+.14*y*uScale.y,p.x*uThornArc.y+y*uScale.y-z*uScale.z*.53);
  }
"""+pfx)
mark='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(mark,"""  if(vKind<-14.0){
   float core=smoothstep(14.76,15.56,-vKind);
   vec3 teal=mix(vec3(.05,.75,.52),vec3(.39,1.,.87),.40+rim*.24+key*.26);
   vec3 light=mix(vec3(.68,1.,.77),vec3(1.,1.,.91),.55+key*.32+spec*.13);
   base=mix(teal,light,core);
   a=mix(.40+.20*rim,.99,core);
  }
"""+mark)
out=s.encode()
if a.reverse or new!='PENDING':assert sha(out)==(old if a.reverse else new)
a.dst.write_bytes(out);print(sha(out))
