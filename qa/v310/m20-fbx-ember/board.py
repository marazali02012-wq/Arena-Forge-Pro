from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
o=Image.new('RGB',(1000,508),'#1c1719');d=ImageDraw.Draw(o)
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
for j,(k,w,b) in enumerate([('740-ally-0-same',740,(173,16,433,153)),('800-enemy-1-same',800,(360,55,675,198))]):
 for row,who in enumerate(('base','final')):
  for c,i in enumerate((8,14,20,29)):
   f=Path(f'/tmp/m20-{who}-movie/motion/{k}/{i:04}.jpg')
   im=Image.open(f);z=im.width/w
   x,y=c*250+3,(j*2+row)*127+4
   o.paste(im.crop(tuple(round(v*z) for v in b)).resize((243,103)),(x,y))
   label='Önce' if who=='base' else 'Sonra'
   d.text((x,y+106),f'{label} · {i*40} ms',font=ft,fill='white')
o.save('deliver/qa/v310/m20-fbx-ember/gorsel.jpg',quality=86,optimize=True)
