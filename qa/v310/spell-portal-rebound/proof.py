from PIL import Image, ImageDraw
from pathlib import Path
import sys
for q,k in [('normal','ally-1-4-740-plain'),('low','ally-1-4-800-dual')]:
 def find(t,i):return Path(q+'-'+t)/f'{k}-{i}.png'
 idx=[4,12,32,52,80,104] if q=='normal' else [4,12,34,50,76,110]
 first=Image.open(find('new',12)); print(q,first.size)
 box=(44,67,328,192) if q=='normal' else (35,62,765,208)
 if first.width>1000:
  r=first.width/int(k.split('-')[3])
  box=tuple(round(a*r) for a in box)
 sheet=Image.new('RGB',(1080,560),'#101218');d=ImageDraw.Draw(sheet)
 d.text((10,8),q.upper()+' | left: existing / right: candidate',fill='#eee')
 for n,i in enumerate(idx):
  x=(n%2)*540;y=28+(n//2)*175
  d.text((x+6,y),f'{(i+1)*.04:.2f}s after cast',fill='#fff')
  for col,t in enumerate(['old','new']):
   src=Image.open(find(t,i)).convert('RGB')
   if q=='low':
    scale=src.width/800
    crops=[src.crop(tuple(round(v*scale) for v in b)) for b in [(44,66,335,203),(635,66,773,203)]]
    a=Image.new('RGB',(sum(x.width for x in crops)+6,crops[0].height),'#1e1e25');a.paste(crops[0],(0,0));a.paste(crops[1],(crops[0].width+6,0))
   else:a=src.crop(box)
   a.thumbnail((263,152),Image.Resampling.LANCZOS)
   sheet.paste(a,(x+col*270,y+14))
 sheet.save(q.upper()+'.webp',quality=90)
if '--clip' in sys.argv:
 P=Path('clip');P.mkdir(exist_ok=True)
 k='ally-1-4-740-plain'
 for j,i in enumerate(range(0,132,2)):
  frame=Image.new('RGB',(740,360),'#000')
  old,new=[Image.open(Path('normal-'+t)/f'{k}-{i}.png').convert('RGB').resize((740,360),Image.Resampling.LANCZOS) for t in ['old','new']]
  # Full field 1:1, before first, then full candidate. At the end use a clear comparison crop.
  for stage,im in enumerate((old,new)):
   f=im.copy();d=ImageDraw.Draw(f);d.rounded_rectangle((275,327,465,350),5,fill='#15131e')
   d.text((285,332),'ONCE / ESKI' if stage==0 else 'SONRA / YENI EFEKT',fill='#fff')
   f.save(P/f'{stage*66+j:03}.png')
