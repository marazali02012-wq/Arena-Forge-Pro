from pathlib import Path
import re,sys,hashlib,json
s=Path(sys.argv[1]).read_bytes(); assert hashlib.sha256(s).hexdigest()=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
needed='af285Dir af285Foes af285Front af285Hittable af285ValidTarget af285Busy af285Retarget af285Phase af285Begin af285BeginCast af285Impact af285Deflect af285Free af285Drop af285Step af285PoseOf af285Pos af323IsShooter afp298Emit af285NetFx af285ApplyNetFx af285Draw'.split()
for name in needed:
 i=s.index(b'\nfunction '+name.encode()+b'(')+1;k=s.index(b'\n',i);l=s[i:k]
 print((l if l.count(b'{')==l.count(b'}') else s[i:s.index(b'\n}',i)+2]).decode())
for a in [b'AF285_DEFS.afn_sedef_pervane=',b'AF285_VFX.sheetfx = function',b'const AFP298_BODYFX =',b'const B = af285BeginCast;']:
 i=s.index(a)
 if a.startswith(b'const B'):
  ed=s.index(b'\n})();',i)+len(b'\n})();');print('(function(){\n'+s[i:ed].decode());continue
 sep=b'\n};' if not a.startswith(b'const') else b';'
 print(s[i:s.index(sep,i)+len(sep)].decode())
print('const AFP298_MAP={'+re.search(rb"afn_sedef_pervane:\s*\[\{s:31,[^\n]+",s)[0].decode().rstrip(',')+'};')
i=s.index(b'"afn_sedef_pervane":{"cell":')
g,_=json.JSONDecoder().raw_decode(s[i+len(b'"afn_sedef_pervane":'):i+len(b'"afn_sedef_pervane":')+8500].decode(errors='ignore'))
print('const geometry='+json.dumps({'afn_sedef_pervane':g})+';')
i=s.index(b' function draw(u, ctx, now, x, y, px)');k=s.index(b'\n\n function drawFallen',i);print(s[i:k].decode())
