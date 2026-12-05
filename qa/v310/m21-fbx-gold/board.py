from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
o=Image.new('RGB',(1000,504),'#18191e');d=ImageDraw.Draw(o);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
for r,(k,w,crop) in enumerate([('740-ally-0-same',740,(160,20,448,149)),('800-enemy-1-same',800,(350,56,671,198))]):
 for j,side in enumerate(('base','v4')):
  for i,n in enumerate([14,22,27,43]):
   im=Image.open(f'/tmp/m21-{side}-movie/motion/{k}/{n:04}.jpg');z=im.width/w
   x,y=i*250+3,(r*2+j)*126+3
   o.paste(im.crop(tuple(round(t*z) for t in crop)).resize((243,104)),(x,y))
   d.text((x,y+106),f'{"Önce" if side=="base" else "Sonra"} · {n*40} ms',font=f,fill='white')
o.save('deliver/qa/v310/m21-fbx-gold/gorsel.jpg',quality=86,optimize=True)
