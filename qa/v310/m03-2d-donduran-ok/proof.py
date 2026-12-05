from pathlib import Path
import subprocess
from PIL import Image,ImageDraw,ImageFont
B,C=Path('base'),Path('try'); D=Path('video');D.mkdir(exist_ok=True)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def text(d,p,t,n,color='#eff5fb',reg=False): d.text(p,t,font=ImageFont.truetype(REG if reg else FONT,n),fill=color)
files=sorted((C/'motion/original/ally').glob('*.png'))
assert files
for i,p in enumerate(files):
 im=Image.new('RGB',(892,594),'#0e1b26');d=ImageDraw.Draw(im)
 text(d,(22,18),'M3  /  DONDURAN OK',33)
 text(d,(22,62),'Orman Okçusu · Gerçek oyun karesi · Yavaş çekim',22,'#a6cadc',True)
 for j,(name,f) in enumerate([('MEVCUT',B/'motion/original/ally'/p.name),('2D ADAY',p)]):
  y=100+222*j
  text(d,(23,y),name,18,'#c4e6f6')
  im.paste(Image.open(f).convert('RGB').resize((660,188),Image.Resampling.LANCZOS),(24,y+25))
 if i==0:
  text(d,(705,374),'Yayı ger',18,'#a6d8ee')
 elif i<len(files)*.52:
  text(d,(705,374),'Oku bırak',18,'#a6d8ee')
 else:
  text(d,(705,374),'Buzlu isabet',18,'#a6d8ee')
 text(d,(704,443),'Hasar aynı.',16,'#b9c9d4',True)
 text(d,(704,467),'Çizim aynı.',16,'#b9c9d4',True)
 im.save(D/f'{i:05d}.jpg',quality=92)
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-framerate','12','-i',str(D/'%05d.jpg'),'-vf','fps=24,tpad=stop_mode=clone:stop_duration=0.6','-pix_fmt','yuv420p','-c:v','libx264','-crf','18','-movflags','+faststart','Arena_Forge_M3_Donduran_Ok.mp4'],check=True)
