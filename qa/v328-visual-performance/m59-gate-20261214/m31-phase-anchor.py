from pathlib import Path
from hashlib import sha256
import sys
BASE='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
verify=lambda b: sha256(b).hexdigest()
p,out=map(Path,sys.argv[1:3]);raw=p.read_bytes()
assert verify(raw)==BASE
start=b'function afA07Draw('
assert raw.count(start)==1
i=raw.index(start);j=raw.index(b'\n}',i)+2
f=raw[i:j]
before=b" if(!(key==='walk'"
after=b" if(key!=='walk')st.wkX=x;\n"+before
assert f.count(before)==1 and after not in f
new=f.replace(before,after,1)
patched=raw[:i]+new+raw[j:]
assert patched[:i]+new.replace(after,before,1)+patched[i+len(new):]==raw
with out.open('xb') as stream: stream.write(patched)
print(verify(patched))
