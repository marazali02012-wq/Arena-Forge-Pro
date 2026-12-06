from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,sys
out=Path('movie');out.mkdir(exist_ok=True)
roots=[Path('base-normal'),Path('new-normal')]
data=json.loads((roots[1]/'matrix.json').read_text())
font=ImageFont.truetype('DejaVuSans.ttf',19)
small=ImageFont.truetype('DejaVuSans.ttf',13)
idx=0
for mode,title in [('single','Zehir Hidrası / tek hedef'),('crowd','Zehir Hidrası / kalabalık koridor')]:
 row=next(r for r in data if r['arena']=='tower' and r['mode']==mode)
 for i in range(4,56):
  fi=row['trace'][2*i]
  board=Image.new('RGB',(896,248),'#131d21');d=ImageDraw.Draw(board)
  for j,root in enumerate(roots):
   px=row['width'];img=Image.open(root/mode/f'{i:03}.jpg').convert('RGB');sx=img.width/px;sy=img.height/360
   if mode=='single':
    x,y,_=fi['pt'];left,top,w,h=x-104,y-66,208,96
   else:
    x,y,_=fi['pt']; left,top,w,h=x-270,y-82,374,154
   crop=img.crop(tuple(round(v) for v in (left*sx,top*sy,(left+w)*sx,(top+h)*sy)))
   crop.thumbnail((440,183),Image.Resampling.LANCZOS)
   if mode=='single':crop=crop.resize((398,182),Image.Resampling.LANCZOS)
   board.paste(crop,(j*448+(448-crop.width)//2,53))
   d.text((j*448+14,29),['Önce: ortak işaret','Sonra: Hidra asidi'][j],font=small,fill='#e1edef')
  d.text((14,3),title,font=font,fill='#dafeaa')
  d.text((625,9),f'Hasar değişmedi · Etkilenen: {fi["hidra"]}',font=small,fill='#dededc')
  board.save(out/f'{idx:03}.jpg',quality=86);idx+=1
