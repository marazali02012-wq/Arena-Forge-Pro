from pathlib import Path
import sys
old,new=(Path(p).read_bytes() for p in sys.argv[1:3])
a=new.index(b'// Separate spell-only WebGL surface.')
z=new.index(b'function af327DrawFx(){',a)
new=new[:a]+new[z:]
for t in [b'\n afV310RealSpellsBegin();',b"  if(f.ev?.sp?.id==='va_storm')afV310RealWindDraw(f.ev,now);\n",b' afV310RealSpellsComposite();\n']:
 assert new.count(t)==1
 new=new.replace(t,b'')
t=b"else if(o.k==='push'){for(const e of foes){const from=e.x;af327Push(e,o.d,team);if(sp.id==='va_storm')afV310RealWindRecord(ev,e,from);}}"
assert new.count(t)==1
assert new.replace(t,b"else if(o.k==='push'){for(const e of foes)af327Push(e,o.d,team);}") == old
print('Exact byte rollback passed; 2D character, combat, HUD and all other spells unchanged.')
