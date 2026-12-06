from pathlib import Path
from PIL import Image,ImageDraw
import sys
for q,key,dirs,frames in [
 ('normal','ally-1-4-740-plain',['baseline-review','candidate-review'],[8,12,22,62,110,144]),
 ('low','ally-1-4-800-dual',['low-old','low-new'],[8,12,36,62,110,166])]:
 sheet=Image.new('RGB',(1060,510),'#17141f')
 d=ImageDraw.Draw(sheet);d.text((10,8),f'{q.upper()} / once solda, sonra sagda',fill='#fff')
 for j,i in enumerate(frames):
  x=(j%2)*530;y=27+(j//2)*160
  d.text((x+8,y),f'{(i+1)*.04:.2f} sn',fill='white')
  for k,v in enumerate(dirs):
   im=Image.open(Path(v)/f'{key}-{i}.png').convert('RGB');factor=im.width/int(key.split('-')[3])
   def crop(bb):return im.crop(tuple(round(a*factor) for a in bb))
   if q=='low':
    pics=[crop((120,60,470,193)),crop((570,102,723,228))]
    panel=Image.new('RGB',(sum(a.width for a in pics)+6,max(a.height for a in pics)),'#17141f')
    panel.paste(pics[0],(0,0));panel.paste(pics[1],(pics[0].width+6,0))
   else:panel=crop((108,60,548,193))
   panel.thumbnail((259,142),Image.Resampling.LANCZOS);sheet.paste(panel,(x+k*265,y+15))
 sheet.save(q.upper()+'.webp',quality=90)
if '--clip' in sys.argv:
 k='ally-1-4-740-plain'; dest=Path('clip');dest.mkdir(exist_ok=True)
 for v,q in enumerate(['video-old','video-new']):
  for j in range(84):
   im=Image.open(Path(q)/f'{k}-{j*2}.png').convert('RGB').resize((740,360),Image.Resampling.LANCZOS)
   d=ImageDraw.Draw(im);d.rounded_rectangle((269,318,473,345),5,fill='#15121b')
   d.text((280,325),'ONCE / ESKI' if v==0 else 'SONRA / YENI EFEKT',fill='white')
   im.save(dest/f'{v*84+j:03}.png')
