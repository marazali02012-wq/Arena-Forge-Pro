import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
blob=a.src.read_bytes();old='7a6b8e836f3595951fd2caa6ede79620fd0789b5e9f9b21fb88415b32af8ec6d';new='b5cc99a6b0653c29a0a77433f1a0d3b749192448403882eaf96332433baefd97'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(blob)==(new if a.reverse else old)
s=blob.decode()
def edit(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==1,(x[:140],s.count(x))
 s=s.replace(x,y,1)
mark='// Only Canvas primitives actually hidden'
edit(mark,Path(__file__).with_name('bond3d.js').read_text()+'\n'+mark)
edit('function afV310RealSpellsBegin(){afV310ThornCount=0;', 'function afV310RealSpellsBegin(){afV310BondCount=0;afV310ThornCount=0;')
edit('  if(afV310VerdantReceipts.has(u))afV310VerdantDraw(u,v,now);','  if(afV310VerdantReceipts.has(u))afV310VerdantDraw(u,v,now);\n  if(afV310BondReceipts.has(u))afV310BondDraw(u,now);')
edit("if(o.k==='discount'){side.discount=Math.max(side.discount||0,o.a);", "if(o.k==='discount'){const prior=side.discount||0;side.discount=Math.max(prior,o.a);afV310BondGrant(side,sp,prior,o.a);")
edit('const s=af334SideOf(team);if(!s)return;s.discount=0;', 'const s=af334SideOf(team);if(!s)return;const saved=afV310BondSpend(s,type);s.discount=0;')
edit('if(u)af334CapNextMinion(u,cap);}', 'if(u){const applied=af334CapNextMinion(u,cap);if(applied&&saved>0)afV310BondRecord(s,u,saved);}}')
edit('if(aKind<-11.9&&aKind>-14.0){','if((aKind<-11.9&&aKind>-14.0)||aKind<-16.5){')
edit('if(aKind<-14.0){','if(aKind<-14.0&&aKind>-16.5){')
edit('if(vKind<-14.0){','if(vKind<-14.0&&vKind>-16.5){')
mark='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(mark,"""  if(vKind<-16.5){
   float gold=smoothstep(17.74,18.55,-vKind);
   vec3 root=mix(vec3(.17,.17,.054),vec3(.65,.57,.23),.27+.57*key+.16*rim);
   vec3 seed=mix(vec3(.19,.64,.22),vec3(.95,1.,.59),.34+.42*key+.24*spec);
   base=mix(root,seed,gold);
   a=mix(.87,.98,gold);
  }
"""+mark)
out=s.encode()
if a.reverse or new!='PENDING':assert sha(out)==(old if a.reverse else new)
a.dst.write_bytes(out);print(sha(out))
