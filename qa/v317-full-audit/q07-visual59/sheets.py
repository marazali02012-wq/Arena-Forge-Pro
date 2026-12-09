from PIL import Image,ImageDraw
from pathlib import Path
import json,math
for w in (740,800):
 r=json.loads(Path(f'clear-{w}/RESULT.json').read_text())
 assert len(r['rows'])==59 and not r['errors']
 o=Image.new('RGB',(732,1100),(16,17,23));d=ImageDraw.Draw(o)
 for i,z in enumerate(r['rows']):
  im=Image.open(f'clear-{w}/group-{i//6}.png')
  x,y=int(z['x']),int(z['y'])
  p=(i%6*122,i//6*110)
  o.paste(im.crop((x-59,y-84,x+61,y+8)), p)
  d.text((p[0]+4,p[1]+94),f"M{z['m']:02} · {z['px']:.0f} px",fill='white')
 o.save(f'TARAMA-{w}.webp',quality=72)
 print(w,'nominal size',min(z['px'] for z in r['rows']),max(z['px'] for z in r['rows']),'visible',sum(z['visible'] for z in r['rows']))
