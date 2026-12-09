"""Compare real game mode pill in paired captures; report local contrast proxy, not WCAG site certification."""
import json,math,re,sys
from pathlib import Path
from PIL import Image
def lum(p):
 c=[v/255 for v in p]
 return sum(a*b for a,b in zip([.2126,.7152,.0722],[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c]))
def inspect(dir):
 d=json.loads((dir/'result.json').read_text()); out=[]
 assert len(d['rows'])==2 and not d['errors']
 for r in d['rows']:
  l=r['label']; im=Image.open(dir/(r['key']+'.png')).convert('RGB')
  x,y=math.ceil(l['x']),math.ceil(l['y']); w,h=math.floor(l['width']),math.floor(l['height'])
  coords=[(i,j) for i in [x+3,x+4,x+5,x+w-5,x+w-4] for j in range(y+3,y+h-3)]
  vals=sorted(lum(im.getpixel(pt)) for pt in coords); L=vals[math.ceil(len(vals)*.9)-1]
  fg=lum(list(map(int,re.findall(r'\d+',l['fg']))))
  ratio=round((max(fg,L)+.05)/(min(fg,L)+.05),2)
  out.append(dict(arena=r['key'],view=d['width'],estimate=ratio,label=l,source=d['sha256']))
 return out
a=inspect(Path(sys.argv[1]))
if len(sys.argv)==2:
 print(json.dumps(a,ensure_ascii=False,indent=2))
 assert all(x['estimate']>=4.5 for x in a),'mode caption blends with arena in screenshot'
else:
 b=inspect(Path(sys.argv[2]))
 for x,y in zip(a,b):
  assert x['label']['bg']=='rgba(0, 0, 0, 0)' and y['label']['bg']=='rgba(12, 16, 27, 0.84)'
  props=('text','fg','x','y','width','height','font','pointer','textWidth','clientWidth','overlap')
  assert all(x['label'][k]==y['label'][k] for k in props),(x,y)
  assert y['estimate']>=4.5 and y['estimate']>x['estimate'],(x,y)
 print(json.dumps(dict(before=a,after=b),ensure_ascii=False,indent=2))
