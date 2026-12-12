#!/usr/bin/env python3
"""M06: restore seven existing landing frames, only following a confirmed HP hit.

Tested 740/800, both teams and three lanes, 48 paired actual desktop Canvas
scenarios/2112 steps: 12 positive (all 7 frames), 36 negative (no recovery
frame); HP, positions, attack phases and receipts unchanged. Design changes
no game balance/assets: the receipt keys by the original cast. Not a full
match, Android, WebGL or live acceptance. Pass exact private HTML and an
optional fresh output path; rollback is proved byte-for-byte below.
"""
from pathlib import Path
import sys,hashlib,re,subprocess
stock=Path(sys.argv[1]).read_bytes()
h=lambda b:hashlib.sha256(b).hexdigest()
assert h(stock)=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
header=b'<script data-bundled="af_new_minions.js">\n'
meta=re.search(rb'"afn_bulut_dalgici":\{"m":6,[^\n]+?"phases":\[\[24,6\],\[30,11\],null\],"anchor":',stock)
assert meta and len(meta[0])<550
gate=b'   if(d.m===5&&phase===3&&!(u._af290RearUntil>now))return null;'
impact=b'    af285Dmg(u,t,u.atk*1.15,true,\'#e0f9ff\');'
assert stock.index(b'AF285_DEFS.afn_bulut_dalgici={')<stock.index(impact)<stock.index(b'for(const [type,def] of Object.entries(AF285_DEFS))',stock.index(impact))
changes=[
 (meta[0],meta[0].replace(b'[[24,6],[30,11],null]',b'[[24,6],[30,11],[41,7]]')),
 (header,header+b'const afM06LandCast=new WeakMap();\n'),
 (gate,gate+b'\n   if(d.m===6&&phase===3&&(!u._af285C||afM06LandCast.get(u)!==u._af285C))return null;'),
 (impact,b'    if(af285Dmg(u,t,u.atk*1.15,true,\'#e0f9ff\')>0)afM06LandCast.set(u,c);'),
]
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,a[:150]
  s=s.replace(a,b,1)
 return s
new=apply(stock,changes);assert apply(new,[(b,a) for a,b in reversed(changes)])==stock
scripts=list(re.finditer(rb'<script\b[^>]*>([\s\S]*?)</script>',new,re.I))
touched=[m[1] for m in scripts if any(a in m[1] for a in (b'const afM06LandCast',b'afM06LandCast.set(u,c)'))]
assert len(touched)==2
for x in touched:subprocess.run(['node','--check'],input=x,check=True)
print(h(new),len(new),'reverse-exact','2-inline-scripts-parsed')
if len(sys.argv)>2:
 with Path(sys.argv[2]).open('xb') as f:f.write(new)
