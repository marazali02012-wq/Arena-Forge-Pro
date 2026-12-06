import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true');a=p.parse_args()
blob=a.src.read_bytes()
old='8da2e0615e95922a0a8ba48a191c16e3c46adccc14fef13fc820f222570ef7f2';new='a489a95a3a6428137880ebc0f2304fe3fa91c35755af910714a2b493b40a58ed'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(blob)==(new if a.reverse else old)
s=blob.decode()
def edit(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==1,(x[:140],s.count(x))
 s=s.replace(x,y,1)
mark='// Only Canvas primitives actually hidden'
edit(mark,Path(__file__).with_name('verdant3d.js').read_text()+'\n'+mark)
edit('function afV310RealSpellsBegin(){afV310ArmorDraws=0;', 'function afV310RealSpellsBegin(){afV310VerdantCount=0;afV310ArmorDraws=0;')
edit('  af264DrawUnitState(u,v);\n  if(af263CuesDrawn', '  af264DrawUnitState(u,v);\n  if(afV310VerdantReceipts.has(u))afV310VerdantDraw(u,v,now);\n  if(af263CuesDrawn')
edit('af327HealUnit(f,o.pct?f.maxHp*o.pct*sm:o.a*sm,null);side.heal+=h;','af327HealUnit(f,o.pct?f.maxHp*o.pct*sm:o.a*sm,null);side.heal+=h;if(sp.id===\'te_circle\'&&h>0)afV310VerdantRecord(ev,f,h);')
edit('if(aKind<0.0){','if(aKind<0.0&&aKind>-11.9){')
x='  float kind=aKind;'
edit(x,"""  if(aKind<-11.9){
   mat2 spin=mat2(uChain.x,uChain.y,-uChain.y,uChain.x);
   p.xy=spin*p.xy;
   vNormal=normalize(vec3(spin*vNormal.xy,vNormal.z));
  }
"""+x)
edit('if(vKind<-9.5){','if(vKind<-9.5&&vKind>-11.9){')
mark='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(mark,"""  if(vKind<-11.9){
   float vein=smoothstep(12.80,13.26,-vKind);
   vec3 leaf=mix(vec3(.025,.25,.14),vec3(.56,1.0,.66),.36+.53*key+.11*rim);
   vec3 gold=mix(vec3(.64,.88,.14),vec3(1.,1.,.75),.54+.30*key+.16*spec);
   base=mix(leaf,gold,vein);
   a=mix(.52+.28*key,.91+.09*spec,vein)*(1.-.31*smoothstep(.28,.77,vLocal.z));
  }
"""+mark)
out=s.encode()
if a.reverse or new!='PENDING':assert sha(out)==(old if a.reverse else new)
a.dst.write_bytes(out);print(sha(out))
