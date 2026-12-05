"""Side by side actual game frames; 12 fps playback for readable inspection."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
def ft(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def make(kind,team,i):
 im=Image.new('RGB',(1024,420),'#101923');d=ImageDraw.Draw(im)
 d.text((16,12),'M4 Sıçrayan Koçbaşı · '+('Normal kafa vuruşu' if kind=='normal' else 'Koçbaşı İnişi'),font=ft(26),fill='#fff4df')
 d.text((16,56),'Önce',font=ft(19),fill='#e0e9f2')
 d.text((519,56),'Sonra · FBX hareketi',font=ft(19),fill='#ffddaa')
 for x,label in [(16,'before'),(519,'after')]:
  folder=f'm04-second-{label}' if kind=='normal' else f'm04-{label}-{kind}'
  a=Image.open(f'{folder}/{team}-{i}.png').convert('RGB')
  if kind=='normal':
   left=42 if team=='ally' else 71
   a=a.crop((left,7,left+207,131))
  else:
   left=92 if team=='ally' else 150
   a=a.crop((left,0,left+221,131))
  im.paste(a.resize((489,287),Image.Resampling.LANCZOS),(x,88))
 d.text((16,390),('Mavi' if team=='ally' else 'Kırmızı')+' takım · Oyun içi kayıt · Yavaş gösterim',font=ft(16),fill='#bacbd8')
 return im
out='m04-fbx-onizleme.mp4'
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1024x420','-r','12','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
 for k in ('normal','special'):
  for side in ('ally','enemy'):
   for i in (range(35,56) if k=='normal' else range(8,37)):
    b=make(k,side,i).tobytes()
    for _ in range(3 if (k=='normal' and 40<=i<=46) or (k=='special' and 18<=i<=24) else 1):p.stdin.write(b)
 p.stdin.close()
 assert p.wait()==0
proof=Image.new('RGB',(896,732))
for j,(k,n) in enumerate([('normal',44),('special',20)]):
 proof.paste(make(k,'ally',n).resize((896,366),Image.Resampling.LANCZOS),(0,j*366))
proof.save(Path(__file__).with_name('proof.webp'),quality=83,method=6)
