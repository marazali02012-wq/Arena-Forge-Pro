from pathlib import Path
import re,sys,hashlib
s=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(s).hexdigest()==(sys.argv[2] if len(sys.argv)==3 else 'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743')
names='af285Foes af285Front af285Phase af285Begin af285Retarget af285BeginCast af285Impact af285Bolt af285Hittable af285ValidTarget af285Dir af285Pushable af285Bite af285Delay af285Free af285Pos afp177Release af285PullStart af285PullStep af285Ease afM54Begin afM54Braid afM54Read afM54Fly afM54Cord afM53Ribbon afA09GlyphLive afp298Emit af285NetFx af285ApplyNetFx af285PoseOf afA09Draw'.split()
for name in names:
 i=s.index(b'\nfunction '+name.encode()+b'(')+1;k=s.index(b'\n',i);l=s[i:k]
 print((l if l.count(b'{')==l.count(b'}') else s[i:s.index(b'\n}',i)+2]).decode())
for a in [b'AF285_DEFS.afn_kirik_kuklaci=',b'AF285_VFX.sheetfx = function',b'const afA09GlyphCasts=',b'const M54_TUG=',b'const afM54Kind=',b'let afM54Shots=',b'const AFP298_BODYFX =']:
 i=s.index(a);sep=b'\n};' if a.startswith(b'AF285_') else b';';print(s[i:s.index(sep,i)+len(sep)].decode())
print('const AFP298_MAP={'+re.search(rb"afn_kirik_kuklaci:\s*\[\{s:28,[^\n]+",s)[0].decode().rstrip(',')+'};')
m=re.search(rb'afA09Boxes=(\[\[.*?\]\]),afA09Sockets=(\[\[.*?\]\]);',s);assert m;print('const '+m[0].decode())
i=s.index(b'const B = af285BeginCast;');end=s.index(b'\n})();',i)+len(b'\n})();')
print('(function(){\n'+s[i:end].decode())
