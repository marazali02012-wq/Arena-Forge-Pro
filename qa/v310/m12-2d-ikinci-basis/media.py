from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
import json
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F=ImageFont.truetype(font,21);S=ImageFont.truetype(font,15);P=ImageFont.truetype(font,14)
def label(d,xy,s,font,fill): d.text(xy,s,font=font,fill=fill)
def crop(base,key,ix):
 im=Image.open(Path(base)/key/f'{ix:03d}.png').convert('RGB')
 return im.crop((195,50,545,163)).resize((700,226),Image.Resampling.BICUBIC)
old=json.loads(Path('orig/traces.json').read_text());new=json.loads(Path('next/traces.json').read_text())
frames=Path('media-frames');frames.mkdir(exist_ok=True)
for j,team in enumerate(['ally','enemy']):
 key='740-1-'+team+'-normal'
 run=next(c for c in new if c['label']==key)
 hit=next(i for i,r in enumerate(run['trace']) if r['hits'])
 for i,r in enumerate(run['trace']):
  im=Image.new('RGB',(720,568),'#121b29');d=ImageDraw.Draw(im)
  label(d,(10,8),'M12 MIZRAK USTASI  •  '+('DOST' if team=='ally' else 'RAKİP'),F,'#f4e7cc')
  label(d,(10,36),'ÖNCE',S,'#b8c7d9');im.paste(crop('orig',key,i),(10,57))
  label(d,(10,297),'SONRA',S,'#9ae8c5');im.paste(crop('next',key,i),(10,318))
  state='Mızrağı çekme' if r['phase']==1 else 'İlk hamleye hazırlanıyor' if r['phase']==2 else 'İkinci isabet ve geri itme' if len(r['hits'])==2 and r['phase']==3 else 'İlk isabet ve geri çekiş' if r['hits'] and r['phase']==3 else 'Toparlanma' if i>hit else 'Bekleme'
  label(d,(10,547),state+'  •  Aynı savaş, aynı yakınlaştırma',P,'#e8e4d9')
  im.save(frames/f'{40*j+i:03d}.png')
 if team=='ally':
  starts=[hit,hit+2,next(i for i,r in enumerate(run['trace']) if len(r['hits'])==2),next(i for i,r in enumerate(run['trace']) if len(r['hits'])==2)+2]
  board=Image.new('RGB',(720,4*149+22),'#121b29');bd=ImageDraw.Draw(board)
  label(bd,(8,3),'ÖNCE (solda)  /  SONRA (sağda)   •   gerçek oyun kareleri',S,'#f4e7cc')
  for j,(name,i) in enumerate(zip(('İlk mızrak isabeti','Ara geri çekiş','İkinci mızrak isabeti','İkinci darbe tepkisi'),starts)):
   label(bd,(10,24+j*149),name,P,'#9ae8c5')
   board.paste(crop('orig',key,i).resize((350,113),Image.Resampling.LANCZOS),(8,45+j*149))
   board.paste(crop('next',key,i).resize((350,113),Image.Resampling.LANCZOS),(362,45+j*149))
  board.save('before-after.jpg',quality=84,optimize=True)
