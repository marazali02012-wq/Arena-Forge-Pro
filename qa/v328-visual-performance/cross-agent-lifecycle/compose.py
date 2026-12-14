"""Compose six independently reviewed input lifecycle edits, preserving both private parents."""
from pathlib import Path
import hashlib,os,sys,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
pins=['aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd','2bb44180063c285e1a131269a45d3128b963642a2900ad11a4c309f4312540fd']
manual,overlay,selection=[json.loads(Path(p).read_text()) for p in sys.argv[3:6]]
assert all(x['base']==pins[0] for x in [manual,overlay,selection])
changes=[(x['old'].encode(),x['new'].encode()) for x in [manual,overlay]+selection['steps']]
def apply(s,edits):
 spans=[]
 for a,b in edits:
  i=s.find(a);assert i>=0 and s.find(a,i+1)<0,a[:80]
  spans.append((i,i+len(a),b))
 spans.sort();assert all(x[1]<=y[0] for x,y in zip(spans,spans[1:]))
 parts=[];at=0
 for a,b,n in spans:parts.extend((s[at:a],n));at=b
 parts.append(s[at:]);return b''.join(parts)
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
for i,p in enumerate(sys.argv[1:3]):
 s=Path(p).read_bytes();assert sha(s)==pins[i]
 if i==0:
  for seq,pin in [(changes[:1],manual['candidate']),(changes[1:2],overlay['candidate']),(changes[:2],overlay['combined']),(changes[2:],selection['candidate'])]:assert sha(apply(s,seq))==pin
 out=apply(s,changes);assert apply(out,[(b,a) for a,b in changes])==s
 if i==0:assert sha(out)=='e884b3d7631285998bef6c8551cd6c2efb440f1bd065e146c73ac479192393dd'
 a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
 modified=[j for j,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert len(modified)==1
 subprocess.run(['node','--check'],input=b[modified[0]][1],check=True)
 with os.fdopen(os.open(sys.argv[6+i],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(sys.argv[6+i]).read_bytes())==sha(out)
 print(json.dumps({'base':pins[i],'sha256':sha(out),'bytes':len(out),'script':modified,'anchors':len(changes),'reverse':True}))
