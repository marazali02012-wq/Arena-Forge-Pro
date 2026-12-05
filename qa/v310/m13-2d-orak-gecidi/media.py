from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
import json
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F=ImageFont.truetype(font,21);S=ImageFont.truetype(font,15);P=ImageFont.truetype(font,14)
def label(d,xy,s,font,fill): d.text(xy,s,font=font,fill=fill)
def crop(base,key,ix):
 im=Image.open(Path(base)/key/f'{ix:03d}.png').convert('RGB')
 return im.crop((195,50,545,163)).resize((700,226),Image.Resampling.BICUBIC)
new=json.loads(Path('next/traces.json').read_text());sn=json.loads(Path('single-next/traces.json').read_text())
frames=Path('media-frames');frames.mkdir(exist_ok=True)
for j,(team,mode) in enumerate([('ally','single'),('ally','normal'),('enemy','normal')]):
 key='740-1-'+team+'-'+mode
 before='single-old' if mode=='single' else 'orig'
 after='single-next' if mode=='single' else 'next'
 run=next(c for c in (sn if mode=='single' else new) if c['label']==key)
 hit=next(i for i,r in enumerate(run['trace']) if r['hits'])
 for i,r in enumerate(run['trace']):
  im=Image.new('RGB',(720,568),'#121b29');d=ImageDraw.Draw(im)
  label(d,(10,8),'M13 ELİT KADIN SAVAŞÇI  •  '+('TEK HEDEF' if mode=='single' else 'DOST' if team=='ally' else 'RAKİP'),F,'#f4e7cc')
  label(d,(10,36),'ÖNCE',S,'#b8c7d9');im.paste(crop(before,key,i),(10,57))
  label(d,(10,297),'SONRA',S,'#9ae8c5');im.paste(crop(after,key,i),(10,318))
  state='Baltayı geri alma' if r['phase']==1 else 'Gövdeyle savuruşa hazırlanma' if r['phase']==2 else f'Gerçek temas: {len(r["hits"])} hedef' if r['hits'] and r['phase']==3 else 'Toparlanma' if i>hit else 'Bekleme'
  label(d,(10,547),state+'  •  Aynı savaş, aynı yakınlaştırma',P,'#e8e4d9')
  im.save(frames/f'{40*j+i:03d}.png')
 if team=='ally' and mode=='normal':
  starts=[next(i for i,r in enumerate(run['trace']) if r['phase']==1 and r['p']>.70),hit-1,hit,hit+2]
  board=Image.new('RGB',(720,4*149+22),'#121b29');bd=ImageDraw.Draw(board)
  label(bd,(8,3),'ÖNCE (solda)  /  SONRA (sağda)   •   gerçek oyun kareleri',S,'#f4e7cc')
  for j,(name,i) in enumerate(zip(('Baltayı geri alma','Savuruş öncesi','Üç hedefe isabet','Hedeflerin darbe tepkisi'),starts)):
   label(bd,(10,24+j*149),name,P,'#9ae8c5')
   board.paste(crop(before,key,i).resize((350,113),Image.Resampling.LANCZOS),(8,45+j*149))
   board.paste(crop(after,key,i).resize((350,113),Image.Resampling.LANCZOS),(362,45+j*149))
  board.save('before-after.jpg',quality=84,optimize=True)
