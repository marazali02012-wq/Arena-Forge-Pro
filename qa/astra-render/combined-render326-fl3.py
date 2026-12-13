"""Combine the two independently staged FL3 render recipes without promoting."""
from pathlib import Path
import hashlib,runpy,sys
root=Path(__file__).resolve().parent
base=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(base).hexdigest()=='a210e0a485a74e3f230c08a88f881e245df6d1a1797c2dc165330862dc6ef4b4'
a=runpy.run_path(str(root/'reservation326-fl3.py')); b=runpy.run_path(str(root/'depth326-fl3.py'))
assert hashlib.sha256(a['transform'](base)).hexdigest()=='616228333662162c4ce9b38e12feb17cfa7b0a0a536f1b1f908f5fc0a7f0ebcd'
assert hashlib.sha256(b['transform'](base)).hexdigest()=='aefc06d199b8727cffc93d4b2625691cd867caa8ed00f8b0fe19d1bd6303d4be'
def apply(raw,edits):
 s=raw.decode()
 for old,new in edits:
  assert s.count(old)==1 and new not in s
  s=s.replace(old,new)
 return s.encode()
edits=a['EDITS']+b['EDITS']
x=apply(base,edits)
assert x==apply(base,b['EDITS']+a['EDITS'])
rev=x.decode()
for old,new in reversed(edits):
 assert rev.count(new)==1
 rev=rev.replace(new,old)
assert rev.encode()==base
assert hashlib.sha256(x).hexdigest()=='dbae276cece329cb69284feec6fd27e51c7e8ee6c9963dc31250b9a5dbf1ece9'
with open(sys.argv[2],'xb') as f:f.write(x)
print(len(x),hashlib.sha256(x).hexdigest())
