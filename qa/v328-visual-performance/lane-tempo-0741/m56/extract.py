from pathlib import Path
import re,sys,hashlib,json,base64,io
from PIL import Image
s=sys.stdin.buffer.read() if sys.argv[1]=='-' else Path(sys.argv[1]).read_bytes();sha=lambda x:hashlib.sha256(x).hexdigest()
assert sha(s)==(sys.argv[3] if len(sys.argv)>3 else 'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743')
names='af285Allies af285Foes af285Front af285Phase af285Begin af285Retarget af285BeginCast af285Impact af285Hittable af285Dir af285Free af327Timed afM56Poly afM56Read afM56Mallet afBulkDrawProps afp298Emit af285NetFx af285ApplyNetFx'.split()
for name in names:
 i=s.index(b'\nfunction '+name.encode()+b'(')+1;k=s.index(b'\n',i);l=s[i:k]
 print((l if l.count(b'{')==l.count(b'}') else s[i:s.index(b'\n}',i)+2]).decode())
marker=b'const afM56TempoReceipt=new WeakSet();'
if marker in s:
 assert s.count(marker)==1
 print(marker.decode())
for a in [b'AF285_DEFS.afn_mantar_davulcusu=',b'AF285_VFX.sheetfx = function',b'const M56_WORK=',b'const afM56Clamp=',b'const AFP298_BODYFX =']:
 i=s.index(a);sep=b'\n};' if a.startswith(b'AF285_') else b';';print(s[i:s.index(sep,i)+len(sep)].decode())
print('const AFP298_MAP={'+re.search(rb"afn_mantar_davulcusu:\s*\[\{s:34,[^\n]+",s)[0].decode().rstrip(',')+'};')
i=s.index(b'const B = af285BeginCast;');end=s.index(b'\n})();',i)+len(b'\n})();')
print('(function(){\n'+s[i:end].decode())
assets={}
for m in re.finditer(rb'"afn_mantar_davulcusu/([^"]+)":"data:image/webp;base64,([^"]+)',s):
 d=base64.b64decode(m[2],validate=True);im=Image.open(io.BytesIO(d)).convert('RGBA');assert im.getchannel('A').getbbox();assets[m[1].decode()]=[im.size,sha(d)]
for t in [b'afBulkAtlases',b'afBulkBodyExtras']:
 i=s.index(b'const '+t+b'=')+len(b'const '+t+b'=');g,_=json.JSONDecoder().raw_decode(s[i:i+2000000].decode(errors='ignore'));assets[t.decode()]='afn_mantar_davulcusu' in g
if len(sys.argv)>2 and sys.argv[2]!='-':Path(sys.argv[2]).write_text(json.dumps(assets,indent=2))
