from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
old=Path('../arena-video-audit/m10-current/motion')
new=Path('good/motion')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
font2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
for key,side,x,y in [('740-ally-0-same','Mavi • Üst',306,83),('800-enemy-1-same','Kırmızı • Orta',472,149)]:
 if not (new/key/'0060.jpg').exists():continue
 out=Image.new('RGB',(960,392),'#171520');d=ImageDraw.Draw(out)
 d.text((12,2),f'M10 Kızıl Düellocu  ·  {side}  ·  üst eski, alt yeni',font=font2,fill='#f0e1db')
 for j,(f,title) in enumerate([(10,'Hazırlık'),(15,'Özel / temas'),(25,'Normal / temas'),(54,'Hedef işareti')]):
  d.text((j*240+10,32),title,font=font,fill='#eac9bd')
  for k,src in enumerate((old,new)):
   im=Image.open(src/key/f'{f:04}.jpg').convert('RGB');scale=im.width/int(key[:3])
   box=tuple(round(v*scale) for v in (x-59,y-44,x+70,y+44))
   im=im.crop(box).resize((230,156),Image.Resampling.LANCZOS)
   out.paste(im,(j*240+5,58+k*162))
 out.save(f'board-{key}.jpg',quality=87,optimize=True)
