"""Exact-stock M28 conditional visual pool receipt, no mechanic or sprite changes."""
from pathlib import Path
from hashlib import sha256
import sys
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
TRIAL='6a78d5983868400b686ccb87f0274da6eb2b9ed11f9bc468870e1c4e5857ec49'
HUNKS=[(63294960,
  b'AF285_DEFS.af37_lav_golemi={',
  b'const afM28PoolByCast=new WeakMap();\nAF285_DEFS.af37_lav_golemi={'),
 (63295488,
  b'    AF285_POOLS.push({source:u,lane:u.lane,x,atk:u.atk,next:elapsed+.2,end:elapsed+3});',
  b'    const pool={source:u,lane:u.lane,x,atk:u.atk,next:elapsed+.2,end:elapsed+3};\n   '
  b' AF285_POOLS.push(pool);afM28PoolByCast.set(c,pool);'),
 (71224389,
  b"    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'&&!afA10ClockFie"
  b'ldReceipt.has(c))continue;',
  b"    if(u.heroType==='af37_lav_golemi'&&e.s===24&&when==='impact'&&!afM28PoolByCast.has(c"
  b"))continue;\n    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'"
  b'&&!afA10ClockFieldReceipt.has(c))continue;')]

def apply(data,reverse=False):
  a,b=(TRIAL,BASE) if reverse else (BASE,TRIAL)
  if sha256(data).hexdigest()!=a:raise ValueError('wrong source pin')
  for _,x,y in (reversed(HUNKS) if reverse else HUNKS):
    if reverse:x,y=y,x
    if data.count(x)!=1:raise ValueError('nonunique hunk')
    data=data.replace(x,y,1)
  if sha256(data).hexdigest()!=b:raise ValueError('wrong result pin')
  return data
if __name__=='__main__':
  q=sys.argv[1:]
  if len(q) not in (1,2) or len(q)==2 and q[1]!='--reverse':raise SystemExit('INPUT [--reverse]')
  sys.stdout.buffer.write(apply(Path(q[0]).read_bytes(),len(q)==2))
