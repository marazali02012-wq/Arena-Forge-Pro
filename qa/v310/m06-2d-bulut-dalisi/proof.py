from pathlib import Path
import subprocess
from PIL import Image,ImageDraw,ImageFont
P=Path('frames');P.mkdir(exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def t(d,x,y,s,n,fill='#eef3fa',plain=False):d.text((x,y),s,font=ImageFont.truetype(R if plain else F,n),fill=fill)
i=0
for team,label,cut in [('ally','DOST TARAFI',(39,0,263,112)),('enemy','RAKİP TARAFI',(24,0,248,112))]:
 a,b=[Path(v)/f'740-1-{team}-dive' for v in ('base','try')]
 frames=sorted(b.glob('*.png'));assert len(frames)>25
 for j,f in enumerate(frames):
  im=Image.new('RGB',(964,488),'#10202c');d=ImageDraw.Draw(im)
  t(d,24,18,'M6  /  BULUT DALIŞI',33)
  t(d,24,64,label+'  ·  Gerçek savaş, yavaş çekim',20,'#b1cde3',True)
  t(d,24,112,'MEVCUT',20); t(d,499,112,'YENİ 2D DALIŞ',20,'#eacb93')
  for k,n in enumerate([a/f.name,f]):
   strip=Image.open(n).convert('RGB').crop(cut).resize((440,220),Image.Resampling.LANCZOS)
   im.paste(strip,(24+k*475,145))
  t(d,24,393,'Yüksel, hedefe dal, vurunca tepki gelsin.' if team=='ally' else 'Rakip havada gizli kalır. İnişte hedef tepki verir.',22)
  t(d,24,431,'Orijinal çizim ve hasar aynı. Hareket yalnızca görsel.',19,'#b1cde3',True)
  for _ in range(3 if j==len(frames)-1 else 1):
   im.save(P/f'{i:05d}.jpg',quality=90);i+=1
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-framerate','12','-i',str(P/'%05d.jpg'),'-vf','fps=24','-pix_fmt','yuv420p','-c:v','libx264','-crf','18','-movflags','+faststart','Arena_Forge_M6_Bulut_Dalisi_TEST.mp4'],check=True)
