"""Private V328 common overlays: use the verified recipe with exact local inputs."""
from pathlib import Path
import hashlib,sys,os,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads(Path(__file__).with_name('manifest.json').read_text())
def apply(s,edits):
 for e in edits:
  a,b=e['old'].encode(),e['new'].encode()
  assert s.count(a)==1,a[:80]
  s=s.replace(a,b,1)
 return s
for idx,p in enumerate(sys.argv[1:3]):
 s=Path(p).read_bytes();assert sha(s)==m['bases'][idx];out=s
 for j,g in enumerate(m['groups']):
  out=apply(out,g)
  if idx==0:assert sha(out)==m['dotStages'][j]
 assert sha(out)==(m['dotStages'][-1] if idx==0 else m['common'])
 assert apply(out,[{'old':e['new'],'new':e['old']} for g in m['groups'][::-1] for e in g[::-1]])==s
 pat=rb'<script\b[^>]*>(.*?)</script\s*>'
 a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]]
 assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]]
 assert changed==[33]
 subprocess.run(['node','--check'],input=b[33][1],check=True)
 with os.fdopen(os.open(sys.argv[idx+3],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(sys.argv[idx+3]).read_bytes())==sha(out)
 print(json.dumps({'base':sha(s),'candidate':sha(out),'bytes':len(out),'anchors':5,'changed':changed,'reverse':True}))
