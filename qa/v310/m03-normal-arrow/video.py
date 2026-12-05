from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def make(i,t):
 im=Image.new('RGB',(960,343),'#111d29');d=ImageDraw.Draw(im)
 d.text((18,10),'M3 Orman Okçusu · Normal ok',font=font(30),fill='#eef7fc')
 d.text((18,62),'ÖNCE · ORTAK IŞIK İZİ',font=font(19),fill='#c8d8e7')
 d.text((492,62),'SONRA · SICAK TONLU AHŞAP OK',font=font(19),fill='#f4d4a4')
 for x,f in [(18,'before'),(492,'after')]:
  a=Image.open(Path(f,f'{t}-{i}.png')).convert('RGB')
  im.paste(a.resize((450,163),Image.Resampling.LANCZOS),(x,95))
 d.text((18,283),('Mavi' if t=='ally' else 'Kırmızı')+' takım · gerçek normal ok · yavaş gösterim',font=font(19),fill='#b6cee2')
 d.text((18,314),'Donduran Ok’un buz mavisi ve isabet efekti aynen duruyor.',font=font(15),fill='#9fbad0')
 return im
make(35,'ally').resize((800,286)).save('proof.webp',quality=80,method=6)
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x344','-r','10','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','M3_Normal_Ok_Onizleme.mp4']
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
 for t in ('ally','enemy'):
  for i in range(29,41):
   im=Image.new('RGB',(960,344),'#111d29');im.paste(make(i,t),(0,0));raw=im.tobytes()
   for _ in range(5 if i in (34,35,36) else 2):p.stdin.write(raw)
 p.stdin.close()
 assert p.wait()==0
