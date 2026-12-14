"""Generate or verify the private M49+M41 V328 test variant."""
from pathlib import Path
import hashlib,os,re,subprocess,sys
base=Path(sys.argv[1]).read_bytes()
sha=lambda x:hashlib.sha256(x).hexdigest()
pin='375607be52fe4f107eccdddfabe5d8e2e64d439f8d10175416cdf740e7290a21'
target='54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8'
assert sha(base)==pin
a=b'w.confirmed=true;w.uid=v.uid;w.x=v.x;w.at=elapsed;w.d=d;w.root=root;'
b=a+b'\n if(d>0||root)w.f.x1=v.x;'
assert base.count(a)==1 and b not in base
new=base.replace(a,b,1)
assert sha(new)==target and new.count(b)==1 and new.replace(b,a,1)==base
relevant=[x[1] for x in re.finditer(rb'<script\b[^>]*>(.*?)</script\s*>',new,re.I|re.S) if b in x[1]]
assert len(relevant)==1
subprocess.run(['node','--check'],input=relevant[0],check=True)
if len(sys.argv)==3:
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(new)
 assert sha(Path(sys.argv[2]).read_bytes())==target
print(target,len(new),sha(relevant[0]),'exact reverse',pin)
