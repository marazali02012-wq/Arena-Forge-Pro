from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys
a,b,o=map(Path,sys.argv[1:])
im=Image.new('RGB',(760,330),'#111827')
d=ImageDraw.Draw(im)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
sm=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
d.text((15,9),'Arena V317 · Eski FBX eğrileri, mevcut 2D atlas',fill='#edf3f9',font=font)
for i,(w,key,title) in enumerate([(740,'afn_ayaz_kalkanlisi','Ayaz Kalkanlısı · özel duruş'),(800,'afn_el_arabali_topcu','El Arabalı Topçu · üst gövde')]):
 x=8+377*i
 d.text((x,47),title,fill='#e5eaf2',font=sm)
 for j,f in enumerate([a,b]):
  p=Image.open(f/f'{w}-{key}.jpg')
  center=int(w*(.41 if w==740 else .59))
  part=p.crop((center-52,61,center+52,190)).resize((181,225),Image.Resampling.LANCZOS)
  im.paste(part,(x+j*187,70))
  d.text((x+j*187+5,306),'ÖNCE' if j==0 else 'PAKET',fill='#bdecbd' if j else '#d2daea',font=sm)
im.save(o,'WEBP',quality=84,method=5)
