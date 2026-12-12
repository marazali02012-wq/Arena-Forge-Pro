import hashlib,sys
from pathlib import Path
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
pairs=[
(b"AF285_DEFS.af37_altin_muhafiz={",b"const afM21GrantReceipt=new WeakSet();\nAF285_DEFS.af37_altin_muhafiz={"),
(b"t._af285Aegis=elapsed+4;af285DomeOn(t,'gold');",b"t._af285Aegis=elapsed+4;af285DomeOn(t,'gold');\n    afM21GrantReceipt.add(c);"),
(b"    const gateAtlas=u.heroType==='afn_kapi_ustasi'",b"    if(u.heroType==='af37_altin_muhafiz'&&e.s===26&&when==='impact'&&!afM21GrantReceipt.has(c))continue;\n    const gateAtlas=u.heroType==='afn_kapi_ustasi'")]
z=s
for old,new in pairs:
    assert z.count(old)==1,old
    z=z.replace(old,new)
q=z
for old,new in reversed(pairs):
    assert q.count(new)==1,new
    q=q.replace(new,old)
assert q==s
sys.stdout.buffer.write(z)
