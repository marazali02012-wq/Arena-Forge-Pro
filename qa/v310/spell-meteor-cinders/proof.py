from pathlib import Path
from PIL import Image,ImageDraw
import sys
for q,k,dirs,fs in [
 ('normal','ally-1-4-740-plain',['baseline','normal-new'],[12,22,34,54,72,114]),
 ('low','ally-1-4-800-dual',['low-old','low-new'],[12,22,34,54,72,134])]:
 o=Image.new('RGB',(1060,520),'#19171f'); d=ImageDraw.Draw(o)
 d.text((12,8),f'{q.upper()} / once solda, sonra sagda',fill='#fff')
 for j,i in enumerate(fs):
  x=(j%2)*530;y=27+(j//2)*162;d.text((x+9,y),f'{(i+1)*.04:.2f}s',fill='#fff')
  for n,t in enumerate(dirs):
   im=Image.open(Path(t)/f'{k}-{i}.png').convert('RGB');f=im.width/int(k.split('-')[3])
   a=im.crop(tuple(round(k*f) for k in ((260,45,620,211) if q=='normal' else (254,59,655,241))))
   a.thumbnail((259,144),Image.Resampling.LANCZOS)
   o.paste(a,(x+n*265,y+14))
 o.save(q.upper()+'.webp',quality=91)
if '--clip' in sys.argv:
 dest=Path('clip');dest.mkdir(exist_ok=True); k='ally-1-4-740-plain'
 for v,q in enumerate(['video-old','video-new']):
  for j in range(70):
   im=Image.open(Path(q)/f'{k}-{j*2}.png').convert('RGB').resize((740,360),Image.Resampling.LANCZOS)
   d=ImageDraw.Draw(im);d.rounded_rectangle((270,318,471,345),5,fill='#15121b')
   d.text((280,325),'ONCE / ESKI' if not v else 'SONRA / YENI EFEKT',fill='white')
   im.save(dest/f'{v*70+j:03}.png')
