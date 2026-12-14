"""Opt-in private M41 test build; no file unless an output is supplied."""
import hashlib,re,subprocess,sys
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
pin='97280b127ebb27eabb739bfafb1871ad4bafdd4a63594a372793f6e1a08d5ae8'
assert sha(raw)==pin
base=b"if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring)afM41RingBySheet.set(f,ring);}"
edit=b"if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring){f.lane=ring.lane;f.x0=ring.x;afM41RingBySheet.set(f,ring);}}"
assert raw.count(base)==1 and edit not in raw
result=raw.replace(base,edit,1)
assert result.count(edit)==1 and result.replace(edit,base,1)==raw
assert sha(result)=='375607be52fe4f107eccdddfabe5d8e2e64d439f8d10175416cdf740e7290a21'
one=[m[1] for m in re.finditer(rb'<script\b[^>]*>(.*?)</script\s*>',result,re.I|re.S) if edit in m[1]]
assert len(one)==1
subprocess.run(['node','--check'],input=one[0],check=True)
if len(sys.argv)==3:
 import os
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(result)
print(sha(result),len(result),'changed complete inline script',sha(one[0]))
