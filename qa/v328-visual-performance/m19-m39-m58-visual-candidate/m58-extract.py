from pathlib import Path
import re,sys,hashlib,json
s=sys.stdin.buffer.read(); assert hashlib.sha256(s).hexdigest()=='6d87242cb84785a2dcd277aa93b8cd9b408fd83f17e8683cce5a7432ff80648d'
needed='af285Dir af285Foes af285Front af285Hittable af285ValidTarget af285Busy af285Retarget af285Phase af285Begin af285BeginCast af285Impact af285Deflect af285Free af285Drop af285Step af285PoseOf af285Pos af323IsShooter afp298Emit af285PullStart af285PullStep af285Ease af285Pushable af285Bite afp177Release afp177Step afM58Read afM58Poly afM58Jaw afM58Hit afM58Hold afM58Draw'.split()
for name in needed:
 i=s.index(b'\nfunction '+name.encode()+b'(')+1;k=s.index(b'\n',i);l=s[i:k]
 print((l if l.count(b'{')==l.count(b'}') else s[i:s.index(b'\n}',i)+2]).decode())
for a in [b'AF285_DEFS.afn_gece_yirticisi=',b'AF285_VFX.sheetfx = function',b'const AFP298_BODYFX =',b'const B = af285BeginCast;']:
 i=s.index(a)
 if a.startswith(b'const B'):
  ed=s.index(b'\n})();',i)+len(b'\n})();');print('(function(){\n'+s[i:ed].decode());continue
 sep=b'\n};' if not a.startswith(b'const') else b';'
 print(s[i:s.index(sep,i)+len(sep)].decode())
print('const AFP298_MAP={};')
i=s.index(b'"afn_gece_yirticisi":{"cell":')
g,_=json.JSONDecoder().raw_decode(s[i+len(b'"afn_gece_yirticisi":'):i+len(b'"afn_gece_yirticisi":')+8500].decode(errors='ignore'))
print('const geometry='+json.dumps({'afn_gece_yirticisi':g})+';')
i=s.index(b' function draw(u, ctx, now, x, y, px)');k=s.index(b'\n\n function drawFallen',i);print(s[i:k].decode())

for a in [b'const M58_HOOK=',b'const afM58Kind=',b'const afM58Clamp=',b'let afM58Bites=']:
 i=s.index(a);print(s[i:s.index(b';',i)+1].decode())
