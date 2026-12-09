#!/usr/bin/env python3
"""Keep diagnostic failure reports scoped to living objects and the current match clock."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
doc=src.read_bytes()
assert hashlib.sha256(doc).hexdigest()=='a6cfc4d2c360a447ec4cf55c0834ed07b6b68d96bc9856185df2e892c54a25a9'
def edit(a,b):
 global doc
 assert doc.count(a)==1,a
 doc=doc.replace(a,b)
edit(b'const AFP296_AUDIT={next:0,seen:new Set(),stuck:new WeakMap(),deadSince:new WeakMap()};',
     b'const AFP296_AUDIT={next:0,seen:new WeakMap(),stuck:new WeakMap(),deadSince:new WeakMap()};\nfunction afp296ResetAudit(){AFP296_AUDIT.next=0;AFP296_AUDIT.seen=new WeakMap();AFP296_AUDIT.stuck=new WeakMap();AFP296_AUDIT.deadSince=new WeakMap();}')
edit(b"  const key=(u.uid||0)+':'+reason;if(AFP296_AUDIT.seen.has(key))return;AFP296_AUDIT.seen.add(key);",
     b'  let reasons=AFP296_AUDIT.seen.get(u);if(!reasons){reasons=new Set();AFP296_AUDIT.seen.set(u,reasons);}\n  if(reasons.has(reason))return;reasons.add(reason);')
edit(b'elapsed=0;AFX.clear();enemyClock=',b'elapsed=0;afp296ResetAudit();AFX.clear();enemyClock=')
dst.write_bytes(doc);print(hashlib.sha256(doc).hexdigest())
