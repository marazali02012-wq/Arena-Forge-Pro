from pathlib import Path
import subprocess
from PIL import Image,ImageDraw,ImageFont
D=Path('frames');D.mkdir(exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def t(d,x,y,s,n,fill='#eef3fa',plain=False):d.text((x,y),s,font=ImageFont.truetype(R if plain else F,n),fill=fill)
i=0
for team,label,cut in [('ally','DOST TARAFI',(76,8,242,108)),('enemy','RAKİP TARAFI',(54,8,220,108))]:
 a,b=[Path(v)/f'740-1-{team}-double' for v in ('view-base','view-final')]
 f=sorted(b.glob('*.png'))
 assert len(f)>15
 for j,n in enumerate(f):
  pic=Image.new('RGB',(976,524),'#0d1824');d=ImageDraw.Draw(pic)
  t(d,25,17,'M5  /  RÜZGÂR KESİĞİ',34)
  t(d,25,63,label+'  ·  Gerçek oyun karesi, yavaş çekim',21,'#b3cce2',True)
  t(d,25,109,'MEVCUT',19);t(d,506,109,'ARKAYA DÖNÜŞ VE TEPKİ',19,'#f2d59c')
  for k,g in enumerate([a/n.name,n]):
   o=Image.open(g).convert('RGB').crop(cut).resize((445,268),Image.Resampling.LANCZOS)
   pic.paste(o,(25+481*k,139))
  t(d,25,437,'Alize geçişten sonra ilk hedefe döner. İki hedef zıt yönlere tepki verir.',19)
  t(d,25,469,'Çizim, hasar ve geçiş mesafesi aynı.',19,'#b3cce2',True)
  for _ in range(4 if j==len(f)-1 else 1):
   pic.save(D/f'{i:05d}.jpg',quality=91);i+=1
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-framerate','12','-i',str(D/'%05d.jpg'),'-vf','fps=24','-pix_fmt','yuv420p','-c:v','libx264','-crf','18','-movflags','+faststart','Arena_Forge_M5_Alize_Ruzgar_Kesigi_TEST.mp4'],check=True)
