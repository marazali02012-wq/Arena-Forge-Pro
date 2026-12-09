import hashlib,sys
from pathlib import Path
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='3d472ad5f2fcf6955e0eef09347b9f94d68bca3ab125042bd89613db85115b28'
kernel=Path(__file__).with_name('contact.js').read_bytes()
pairs=[
(b'function afp295DrawGroundShadows(){',kernel+b'function afp295DrawGroundShadows(){'),
(b'const x=laneX(u.x),y=(u._afBattleGhost&&Number.isFinite(u._afBattleGhostY)?u._afBattleGhostY:laneY(u.lane,x));',b'const x=laneX(u.x)+af317BossContact(u,px),y=(u._afBattleGhost&&Number.isFinite(u._afBattleGhostY)?u._afBattleGhostY:laneY(u.lane,x));'),
(b'x=laneX(u.x)+af310ArcherVisualDX(u,px),y=',b'x=laneX(u.x)+af310ArcherVisualDX(u,px)+af317BossContact(u,px),y='),
(b'x=laneX(u.x)+af285PoseDX(u,px)+af310ArcherVisualDX(u,px),k2=',b'x=laneX(u.x)+af285PoseDX(u,px)+af310ArcherVisualDX(u,px)+af317BossContact(u,px),k2=')]
o=s
for a,b in pairs:
 assert o.count(a)==1,a
 o=o.replace(a,b,1)
r=o
for a,b in reversed(pairs):r=r.replace(b,a,1)
assert r==s
Path(sys.argv[2]).write_bytes(o);print(hashlib.sha256(o).hexdigest())
