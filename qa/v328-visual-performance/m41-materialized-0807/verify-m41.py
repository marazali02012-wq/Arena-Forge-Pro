"""Reopen a materialized private M41 variant and prove one-anchor byte scope."""
from pathlib import Path
import hashlib,mmap,stat,sys
from contextlib import ExitStack
sha=lambda x:hashlib.sha256(x).hexdigest()
u,v=map(Path,sys.argv[1:])
old=b"if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring)afM41RingBySheet.set(f,ring);}"
new=old.replace(b'if(ring)afM41RingBySheet.set(f,ring);',b'if(ring){f.lane=ring.lane;f.x0=ring.x;afM41RingBySheet.set(f,ring);}')
with ExitStack() as stack:
 a,b=[stack.enter_context(mmap.mmap(stack.enter_context(p.open('rb')).fileno(),0,access=mmap.ACCESS_READ)) for p in (u,v)]
 assert sha(a)=='97280b127ebb27eabb739bfafb1871ad4bafdd4a63594a372793f6e1a08d5ae8'
 assert sha(b)=='375607be52fe4f107eccdddfabe5d8e2e64d439f8d10175416cdf740e7290a21'
 assert all(stat.S_IMODE(p.stat().st_mode)==0o600 for p in (u,v))
 i=a.find(old);assert i>=0 and a.find(old,i+1)<0
 assert b.find(new)==i and b.find(new,i+1)<0
 assert a[:i]==b[:i] and a[i+len(old):]==b[i+len(new):]
 h=hashlib.sha256()
 with memoryview(b) as view:
  h.update(view[:i]);h.update(old);h.update(view[i+len(new):])
 assert h.hexdigest()==sha(a)
 print({'offset':i,'bytes':len(b),'delta':len(b)-len(a),'reverse':h.hexdigest(),'unchangedOutsideOneAnchor':True})
