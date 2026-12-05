from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
old,new,dst=sys.argv[1:4]
font=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
board=Image.new('RGB',(1080,754),'#101923')
d=ImageDraw.Draw(board)
d.text((24,15),'ARENA FORGE PRO  /  SONSUZ AYAZ',font=font(28),fill='#e5f4fc')
d.text((24,52),'Gerçek oyun motoru · Sol: önce / Sağ: hacimli buz kristalleri',font=font(16),fill='#a5cee4')
d.line((24,82,1056,82),fill='#304857',width=2)
items=[
 ('ally-1-lv1-20.png',(276,62,528,162),'Tek hedef · 1. seviye · buz oturmuş'),
 ('enemy-0-lv4-12.png',(188,46,440,146),'Rakip büyüsü · 4. seviye · dört hedef'),
 ('ally-2-lv7-20.png',(269,130,521,230),'Alt koridor · 7. seviye · dört hedef')]
for i,(name,box,label) in enumerate(items):
 top=94+i*220
 d.text((24,top),label,font=font(17),fill='#cae7f2')
 for x,path in ((24,old),(552,new)):
  im=Image.open(Path(path,name)).convert('RGB').crop(box).resize((504,192),Image.Resampling.LANCZOS)
  board.paste(im,(x,top+24))
board.save(dst,quality=91,optimize=True)
