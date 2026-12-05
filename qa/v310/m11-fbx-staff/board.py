from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
h=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',23)
old,new=Path('before/motion'),Path('final/motion')
for key,bounds,section,nums in [('740-ally-0-same',(237,31,369,117),'Mavi üst · gerçek karşı hamle',[(4,'Savuşturma'),(12,'Asa öne gelir'),(14,'Karşı darbe'),(18,'Toparlanma')]),('800-enemy-1-swap',(420,74,560,167),'Kırmızı orta · normal asa kesişi',[(2,'Hazırlık'),(3,'Normal temas'),(7,'İz söner'),(25,'İkinci vuruş')])]:
 if not (new/key/'0025.jpg').is_file():continue
 o=Image.new('RGB',(960,388),'#191524');d=ImageDraw.Draw(o)
 d.text((10,2),'M11 Dövüş Ustası  ·  '+section+'  ·  üst eski, alt yeni',font=h,fill='#f4dfce')
 for j,(n,l) in enumerate(nums):
  d.text((j*240+7,31),l,font=f,fill='#cfe4d9')
  for t,p in enumerate((old,new)):
   im=Image.open(p/key/f'{n:04}.jpg').convert('RGB');s=im.width/int(key[:3])
   crop=im.crop(tuple(round(x*s) for x in bounds)).resize((230,155),Image.Resampling.LANCZOS)
   o.paste(crop,(j*240+5,58+t*160))
 o.save(f'board-{key}.jpg',quality=86,optimize=True)
