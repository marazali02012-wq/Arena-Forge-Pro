import hashlib,sys
from pathlib import Path
p=Path(sys.argv[1]);data=p.read_bytes()
SUPPORTED_SOURCES = {
    '920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c',
    'a371fe8b3441e6c64cf68823df2ab179a1d80e7a20766c500293b1cb0599abb8',
}
if hashlib.sha256(data).hexdigest() not in SUPPORTED_SOURCES:
    raise SystemExit('Unsupported hit-truth source SHA-256')
a=b"  target.hitFlash=.18;\n  const afp255PositiveAttack="
b=b"  const afp255PositiveAttack="
c=b"target.hp=Math.max(0,target.hp-damage);target.hitFlash=.13;target.killedBy=u.team;const dealt=Math.min(before,Math.max(0,damage));"
d=b"target.hp=Math.max(0,target.hp-damage);target.killedBy=u.team;const dealt=Math.min(before,Math.max(0,damage));if(dealt>0)target.hitFlash=.13;"
assert data.count(a)==data.count(c)==1
out=data.replace(a,b,1).replace(c,d,1)
assert out.count(b)==out.count(d)==1 and out.replace(d,c,1).replace(b,a,1)==data
Path(sys.argv[2]).write_bytes(out)
print(hashlib.sha256(out).hexdigest())
