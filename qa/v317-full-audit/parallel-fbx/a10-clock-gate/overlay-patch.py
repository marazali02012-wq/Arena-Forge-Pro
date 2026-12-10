"""Suppress only A10 legacy #18 on rejected field placement; no stat/asset/serialization schema changes."""
from pathlib import Path
from hashlib import sha256
import sys
r,w,expected=sys.argv[1:4];old=s=Path(r).read_bytes()
H=lambda x:sha256(x).hexdigest()
assert H(s)==expected
pairs=[
 (b'AF285_DEFS.afn_kirik_saat_efendisi={',
  b'const afA10ClockFieldReceipt=new WeakSet();\nAF285_DEFS.afn_kirik_saat_efendisi={'),
 (b"""    AF285_CLOCKS.push({source:u,lane:c.lane,x:c.x,until:elapsed+2.6,next:elapsed,seen:new WeakSet()});
    af285Emit('clock_field',u,{lane:c.lane,x0:c.x,life:2.6});""",
  b"""    AF285_CLOCKS.push({source:u,lane:c.lane,x:c.x,until:elapsed+2.6,next:elapsed,seen:new WeakSet()});
    afA10ClockFieldReceipt.add(c);
    af285Emit('clock_field',u,{lane:c.lane,x0:c.x,life:2.6});"""),
 (b"""    const e = L[i]; if (e.when !== when || (e.at === 'jaw' && !c?.data?.jawStarted)) continue;
    const gateAtlas=""",
  b"""    const e = L[i]; if (e.when !== when || (e.at === 'jaw' && !c?.data?.jawStarted)) continue;
    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'&&!afA10ClockFieldReceipt.has(c))continue;
    const gateAtlas="""),
]
for a,b in pairs:
 assert s.count(a)==1,a
 s=s.replace(a,b,1)
out=s
for a,b in reversed(pairs):
 assert s.count(b)==1,b
 s=s.replace(b,a,1)
assert old==s
# All embedded artwork and all bytes aside the three unique source anchors remain identical.
assert old.count(b'data:image/')==out.count(b'data:image/')
with Path(w).open('xb') as f:f.write(out)
print(H(out))
