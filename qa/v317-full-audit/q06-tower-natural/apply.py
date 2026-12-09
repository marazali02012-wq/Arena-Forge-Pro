"""Limit the visual candidate without touching the battle engine."""
from pathlib import Path
from hashlib import sha256
import sys
src,dst=map(Path,sys.argv[1:3])
base=src.read_bytes()
assert sha256(base).hexdigest()=='982784706d8a45bef592af2bc5029d44ffa0e0fb1edb2a07ceacc150f9f2da3b'
edits=[
 (b'if(!playing||!af316DepthOrdinary(u)||(u._af285AirUntil||0)>elapsed||af323IsShooter(u))return 0;',
  b"if(!playing||!af316DepthOrdinary(u)||u.heroType==='afn_alize_bicakli'||(u._af285AirUntil||0)>elapsed||af323IsShooter(u))return 0;"),
 (b'const max=Math.min(px*.34,H*.043),blend=',b'const max=Math.min(px*.34,H*.024),blend=')
]
data=base
for a,b in edits:
 assert data.count(a)==1
 data=data.replace(a,b)
restored=data
for a,b in reversed(edits):
 assert restored.count(b)==1
 restored=restored.replace(b,a)
assert restored==base
dst.write_bytes(data)
print(sha256(data).hexdigest())
