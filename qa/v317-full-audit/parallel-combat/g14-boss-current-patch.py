from pathlib import Path
import hashlib,sys
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='c5c6bc98499926379536bb054fef7d755637fdf150f8ad5eae96e6d9accafd49'
def repl(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b)
repl(b"function afp295DrawGroundShadows(){\n",b"const afG14BossShadowFrame=new WeakMap();let afG14BossShadowTick=0;\nfunction afp295DrawGroundShadows(){\n  afG14BossShadowTick++;\n")
repl(b"    ctx.drawImage(S.shadow,-w/2,-h/2,w,h);",b"    ctx.drawImage(S.shadow,-w/2,-h/2,w,h);\n    if(u.isBoss||u._af205Boss||u._afp263Boss)afG14BossShadowFrame.set(u,afG14BossShadowTick);")
repl(b" afp286Shadow(x,y,bodyW,.55);",b" if(afG14BossShadowFrame.get(u)!==afG14BossShadowTick)afp286Shadow(x,y,bodyW,.55);")
Path(sys.argv[2]).write_bytes(s)
print(hashlib.sha256(s).hexdigest())
