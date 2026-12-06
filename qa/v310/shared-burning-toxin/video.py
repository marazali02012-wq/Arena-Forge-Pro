from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys,json,statistics
before,after,out=map(Path,sys.argv[1:4]);frames=out/'frames';frames.mkdir(parents=True,exist_ok=True)
fnt='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
a=ImageFont.truetype(fnt,23);b=ImageFont.truetype(fnt,20);c=ImageFont.truetype(fnt,16)
clips=[
 ('ally-both','Kızıl Kuyruk + Zehir Şişesi',0,52,'Yeni alev yükseliyor, Zehirci’nin yeşil sisi kalıyor.'),
 ('ally-cleanse','Şifa zehri temizledi',15,48,'Zehir kayboldu; gerçek yanma süresi değişmedi.'),
 ('enemy-both','Karşı takımda aynı ayrım',11,47,'Oyun motoru, isabet ve can değerleri aynı.')
]
n=0
observed=json.loads((after/'matrix.json').read_text())
for tag,head,start,end,footer in clips:
 team,mode=tag.split('-',1)
 row=next(row for row in observed if row['team']==team and row['mode']==mode);data=row['trace']
 xy=[p['pt'] for p in data if p['pt']]
 cx=statistics.median(p[0] for p in xy);cy=statistics.median(p[1] for p in xy)
 for i in range(start,end):
  name=f'{i:03}.jpg'
  im=Image.new('RGB',(936,408),'#101b25');d=ImageDraw.Draw(im)
  d.text((19,12),head,fill='#f6f9fb',font=a);d.text((22,48),'ÖNCE',fill='#d1ddea',font=b);d.text((478,48),'SONRA',fill='#f5c87e',font=b)
  for x,src in [(18,before),(478,after)]:
   src=Image.open(src/tag/name).convert('RGB')
   W,H=src.size
   # 3/3 actual portrait-origin lanes remain visible in this centered landscape crop.
   x0=int(max(0,min(W-318,cx*W/row["width"]-159)));y0=int(max(0,min(H-216,cy*H/360-129)));box=(x0,y0,x0+318,y0+216)
   crop=src.crop(box).resize((440,299),Image.Resampling.LANCZOS)
   im.paste(crop,(x,74))
  d.text((19,384),footer,fill='#dce8f3',font=c)
  im.save(frames/f'{n:04}.jpg',quality=92);n+=1
print(n)
