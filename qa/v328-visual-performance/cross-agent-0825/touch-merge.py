"""Exact three guard overlay on both pinned private parents; no public payload."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,os
sha=lambda b:hashlib.sha256(b).hexdigest()
pins=['54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8','3da12a83440011eedcba421002d7517423d69f3a9f79bd569cfcb7cd4eb954de']
manifest=json.loads(Path(sys.argv[3]).read_text());drag=json.loads(Path(sys.argv[4]).read_text())
assert manifest['base']==pins[0]
changes=[(v['old'].encode(),v['new'].encode()) for v in manifest['changes']]+[tuple(v.encode() for v in drag)]
def put(s,edits):
 for a,b in edits:
  assert s.count(a)==1,a[:90]
  s=s.replace(a,b,1)
 return s
for i,filename in enumerate(sys.argv[1:3]):
 s=Path(filename).read_bytes();assert sha(s)==pins[i]
 out=put(s,changes);assert put(out,[(b,a) for a,b in reversed(changes)])==s
 assert put(s,list(reversed(changes)))==out
 if i==0:assert sha(out)=='aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd'
 pat=rb'<script\b[^>]*>(.*?)</script\s*>'
 a,b=list(re.finditer(pat,s,re.I|re.S)),list(re.finditer(pat,out,re.I|re.S));assert len(a)==len(b)==116
 edited=[j for j,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert len(edited)==1
 subprocess.run(['node','--check'],input=b[edited[0]][1],check=True)
 fd=os.open(sys.argv[5+i],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
 with os.fdopen(fd,'wb') as f:f.write(out)
 assert sha(Path(sys.argv[5+i]).read_bytes())==sha(out)
 print(json.dumps({'input':pins[i],'candidate':sha(out),'bytes':len(out),'script':edited,'reverse':True}))
