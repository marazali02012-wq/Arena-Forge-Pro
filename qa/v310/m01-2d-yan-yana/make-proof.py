from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys
root=Path(sys.argv[1])
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
regular='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def text(d,xy,t,n,fill='#e9edf9',reg=False):d.text(xy,t,font=ImageFont.truetype(regular if reg else font,n),fill=fill)
tmp=root/'video';tmp.mkdir(exist_ok=True)
frames=sorted((root/'motion/candidate/ally').glob('*.png'))
base=root/'motion/base/ally'
if not frames: raise ValueError('No actual renderer frames')
for i,p in enumerate(frames):
 b=base/p.name
 if not b.exists():raise ValueError(p.name+' no paired game frame')
 a=Image.new('RGB',(960,590),'#101622');d=ImageDraw.Draw(a)
 text(d,(25,20),'M1  /  YAN YANA',34)
 text(d,(26,66),'Arena Forge · 2D hareket denemesi · Yavaş çekim',23,'#b6c5dc',True)
 text(d,(25,120),'MEVCUT',20,'#c2cad9')
 text(d,(492,120),'İKİ ELLİ ADAY',20,'#e0d7bc')
 for idx,f in enumerate([b,p]):
  im=Image.open(f).convert('RGB').resize((440,216),Image.Resampling.LANCZOS)
  a.paste(im,(25+467*idx,151))
 ref=root/'candidate-740-ally-1-skill-1.png'
 if ref.exists():
  a.paste(Image.open(ref).convert('RGB').resize((384,186),Image.Resampling.LANCZOS),(25,385))
 text(d,(428,402),'Kendi çizimi, yeni hareket',22)
 text(d,(428,446),'Aynı iki isabet ve bekleme süresi.',18,'#b6c5dc',True)
 text(d,(428,480),'Yalnız kontrollü yerel savaş.',18,'#b6c5dc',True)
 a.save(tmp/f'{i:05d}.jpg',quality=91)
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-framerate','12','-i',str(tmp/'%05d.jpg'),'-vf','fps=24,tpad=start_duration=0.35:stop_mode=clone:stop_duration=0.65','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart','Arena_Forge_M1_Yan_Yana.mp4'],check=True)
print(len(frames))
