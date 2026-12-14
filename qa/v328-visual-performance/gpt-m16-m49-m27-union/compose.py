from pathlib import Path
import hashlib,sys,os,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='fe3676c0e82d28c075e8d2c041365353c3c2334e3a5c0def75b9e6cdd380519f'
DOT='b3194a830b75adcec63711c798ef180892caf83aa3f2db382384efd8ed0b0245'
DOTNEXT='81492cfdffa306aba6ca7104e4d56e3139aafcac7ef5dcdaac10214c6217161c'
a=b"  {const a14Absorb=u.heroType==='af37_iskelet_kalkanli'?(target.absorb||0):0;const af327d=af327Incoming(u,target,damage,'hit');if(af327d<0)return;damage=af327d>0?Math.max(1,Math.round(af327d)):0;if(!damage&&a14Absorb>0&&a14Absorb>(target.absorb||0))u._afA14ContactAt=elapsed;}"
b=a.replace(b'{const a14Absorb',b"{const a13Absorb=u.heroType==='af37_iskelet_savasci'?(target.absorb||0):0;const a14Absorb").replace(b'At=elapsed;}',b'At=elapsed;if(!damage&&a13Absorb>0&&a13Absorb>(target.absorb||0))u._afA13ContactAt=elapsed;}')
owner=b"  const m53Owner=f.card==='afn_kiragi_dokuyucusu'&&name==='fx_storm_bind'?afM53PostImpactOwners.get(f):null;"
edits=[(a,b),(owner,b"  const m49Root=f.card===afM49Kind&&name==='fx_storm_bind'?afM49RootGlyphs.get(f):null;\n  if(m49Root?._afp177CaptiveBy)return;\n"+owner),(b'let afM49Roots=new WeakMap();',b'let afM49Roots=new WeakMap();\nconst afM49RootGlyphs=new WeakMap();'),(b'  if(!v||v.hp<=0)continue;\n  const z=afM49Roots.get(v);',b'  if(!v||v.hp<=0||v._afp177CaptiveBy)continue;\n  const z=afM49Roots.get(v);'),(b"afM49Roots.set(v,{end:v._af264RootUntil});af285LibEmit(u,'fx_storm_bind',v.x,v.lane,.62,3,11,1.5);",b"afM49Roots.set(v,{end:v._af264RootUntil});const glyph=af285LibEmit(u,'fx_storm_bind',v.x,v.lane,.62,3,11,1.5);if(glyph)afM49RootGlyphs.set(glyph,v);")]
def apply(s,edits):
 for a,b in edits:
  assert s.count(a)==1,a[:100];s=s.replace(a,b,1)
 return s
for i,(p,dst) in enumerate(zip(sys.argv[1:3],sys.argv[3:5])):
 s=Path(p).read_bytes();assert sha(s)==[DOT,BASE][i];out=apply(s,edits);assert apply(out,[(b,a) for a,b in edits[::-1]])==s
 if i==0:assert sha(out)==DOTNEXT
 pat=rb'<script\b[^>]*>(.*?)</script\s*>'
 a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==[33]
 subprocess.run(['node','--check'],input=b[33][1],check=True)
 with os.fdopen(os.open(dst,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(dst).read_bytes())==sha(out)
 print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),anchors=len(edits),changed=changed,reverse=True)))
