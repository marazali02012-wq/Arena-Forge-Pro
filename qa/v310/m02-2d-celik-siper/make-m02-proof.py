from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import subprocess
B,C=Path('m2-base'),Path('m2-candidate-v2')
P=C/'video';P.mkdir(exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def text(d,xy,t,n,c='#edf0f8',regular=False):
 d.text(xy,t,fill=c,font=ImageFont.truetype(R if regular else F,n))
frames=sorted((C/'motion/ally').glob('*.png'))
assert len(frames)==26
for i,p in enumerate(frames):
 a=Image.new('RGB',(960,590),'#101622');d=ImageDraw.Draw(a)
 text(d,(25,19),'M2  /  ÇELİK SİPER',34)
 text(d,(25,66),'Arena Forge · Gövde dönüşü ve 2D kılıç savuruşu',22,'#becadf',True)
 text(d,(25,120),'MEVCUT',20)
 text(d,(492,120),'DÖNÜŞ ADAYI',20,'#e0d7bc')
 for idx,f in enumerate([B/'motion/ally'/p.name,p]):
  a.paste(Image.open(f).convert('RGB').resize((440,238),Image.Resampling.LANCZOS),(25+467*idx,151))
 a.paste(Image.open(C/'740-ally-1-impact.png').convert('RGB').resize((365,178),Image.Resampling.LANCZOS),(25,402))
 text(d,(408,419),'Siper ve isabetler aynı',21)
 text(d,(408,460),'Ek hasar yok. Yavaşlatılmış karşılaştırma.',17,'#becadf',True)
 text(d,(408,501),'Ayrı yerel test; canlı sürüm değil.',17,'#becadf',True)
 a.save(P/f'{i:05d}.jpg',quality=91)
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-framerate','12','-i',str(P/'%05d.jpg'),'-vf','fps=24,tpad=start_duration=0.35:stop_mode=clone:stop_duration=0.65','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart','Arena_Forge_M2_Celik_Siper.mp4'],check=True)
