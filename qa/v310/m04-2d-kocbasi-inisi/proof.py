from pathlib import Path
import subprocess
from PIL import Image,ImageDraw,ImageFont
D=Path('video');D.mkdir(exist_ok=True)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def text(d,xy,t,n,c='#eaf1ff',r=False):d.text(xy,t,fill=c,font=ImageFont.truetype(REG if r else FONT,n))
a,b=[Path(v)/'motion/ally' for v in ['base','try']]
frames=sorted(b.glob('*.png'))
assert len(frames)>22
for i,p in enumerate(frames):
 o=Image.new('RGB',(940,596),'#111a26');d=ImageDraw.Draw(o)
 text(d,(23,17),'M4  /  KOÇBAŞI İNİŞİ',34)
 text(d,(23,63),'Arena Forge · Orijinal 2D çizim · Yavaş çekim',21,'#b1c5dd',True)
 for j,f in enumerate([a/p.name,p]):
  y=105+235*j
  text(d,(23,y),['MEVCUT','YENİ HAREKET'][j],19)
  im=Image.open(f).convert('RGB').resize((710,200),Image.Resampling.LANCZOS)
  o.paste(im,(23,y+25))
 text(d,(756,351),'Çömel',20)
 text(d,(756,387),'Sıçra',20)
 text(d,(756,423),'Yere vur',20)
 text(d,(756,479),'Hasar aynı.',18,'#b1c5dd',True)
 o.save(D/f'{i:05d}.jpg',quality=91)
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-framerate','12','-i',str(D/'%05d.jpg'),'-vf','fps=24,tpad=stop_mode=clone:stop_duration=0.6','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','Arena_Forge_M4_Kocbasi_Inisi_TEST.mp4'],check=True)
