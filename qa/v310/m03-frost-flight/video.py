from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
def ft(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def pic(t,i):
 im=Image.new('RGB',(960,335),'#0f1b2b');d=ImageDraw.Draw(im)
 d.text((18,10),'M3 Orman Okçusu · Donduran Ok',font=ft(29),fill='#f2f7fb')
 d.text((18,62),'ÖNCE · OK HAVADA GÖRÜNMÜYOR',font=ft(17),fill='#d0deed')
 d.text((492,62),'SONRA · BUZ UÇLU OK',font=ft(18),fill='#8ee2f9')
 for x,q in [(18,'old'),(492,'new')]:
  a=Image.open(Path(q,f'{t}-{i}.png')).convert('RGB')
  a=a.resize((450,172),Image.Resampling.LANCZOS)
  im.paste(a,(x,101))
 d.text((18,289),('Mavi' if t=='ally' else 'Kırmızı')+' takım · '+('uçuş' if i<=17 else 'mevcut isabet efekti'),font=ft(20),fill='#b2cae1')
 d.text((18,315),'Gerçek motor · iki görüntü aynı oyun saatinde · yavaş gösterim',font=ft(12),fill='#a0b7cb')
 return im
pic('ally',14).resize((840,294)).save('proof.webp',quality=80,method=6)
cmd=['ffmpeg','-hide_banner','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x336','-r','10','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart','M3_Donduran_Ok_Onizleme.mp4']
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
 for team in ['ally','enemy']:
  for i in range(11,31):
   im=Image.new('RGB',(960,336),'#0f1b2b');im.paste(pic(team,i),(0,0));data=im.tobytes()
   for _ in range(3 if i<=17 else 1):p.stdin.write(data)
 p.stdin.close()
 assert p.wait()==0
