import sys,hashlib,re
s=sys.stdin.buffer.read();h=hashlib.sha256(s).hexdigest();assert h.startswith('6d87242c');print(h)
for n in [b'steel_wall',b'steel_brace',b'_af285Ward',b'af37_agir_zirhli\x27:']:
 for m in re.finditer(re.escape(n),s):
  i=m.start();print(i,s[i-120:i+300].decode(errors='replace').split('data:image/')[0])
for n in [b'const AFP298_MAP =',b'function af327Shield(',b'function af285Draw()']:
 i=s.index(n);j=s.index(b'\n}',i)
 b=s[i:j+2];open('v328-next-m02/'+n.split(b' ')[1].split(b'(')[0].decode()+'.js','wb').write(b)
for a,b,n in [(b'function afp298Emit(u, c, when)',b'AF285_VFX.sheetfx','emit'),(b'AF285_DEFS.af37_agir_zirhli=',b'\n};','def'),(b'const af078Blue=',b'\n','ignore')][:-1]:
 i=s.index(a);j=s.index(b,i);open('v328-next-m02/'+n+'.js','wb').write(s[i:j]+(b'\n};' if n=='def' else b''))
for n in [b'const AFP298_IMG',b'function afp298Img(',b'AF285_VFX.sheetfx=function',b'function af285Retarget(']:
 i=s.find(n)
 if i>=0: print(s[i:i+450].decode(errors="replace").split('data:image')[0])
from PIL import Image
import base64,io
p=s.index(b'const AFP298_SHEETS')
q=list(re.finditer(rb'data:image/[\w+]+;base64,([A-Za-z0-9+/=]+)',s[p:p+4000000]))[:2]
if len(q)>1:
 d=base64.b64decode(q[1][1]); z=Image.open(io.BytesIO(d)).convert('RGBA');print('sheet1',z.size,hashlib.sha256(d).hexdigest())
 z.thumbnail((600,300));bg=Image.new('RGBA',z.size,'#202838');bg.alpha_composite(z);bg.save('v328-next-m02/sheet1-preview.png')
for n in [b'AF285_VFX.steel_slam=',b'const I = af285Impact; af285Impact =',b'function af285Impact(u']:
 i=s.find(n)
 if i>=0: print(s[i:i+970].decode(errors="replace").split('data:image')[0])
