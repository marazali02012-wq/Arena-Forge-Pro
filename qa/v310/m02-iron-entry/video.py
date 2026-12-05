from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def b(t,i):
 im=Image.new('RGB',(960,404),'#101c2a');d=ImageDraw.Draw(im)
 d.text((20,11),'M2 Ağır Zırhlı · Sahaya giriş',font=font(31),fill='#ecf6ff')
 d.text((20,61),'ÖNCE · ORTAK PARLAK HALKA',font=font(20),fill='#d1deec')
 d.text((491,61),'SONRA · DEMİR AYAK İZİ',font=font(20),fill='#8ce4f6')
 for x,p in [(20,'old'),(491,'new')]:
  im.paste(Image.open(Path(p,f'{t}-{i}.png')).convert('RGB').resize((449,241),Image.Resampling.LANCZOS),(x,93))
 d.text((20,358),('Mavi takım' if t=='ally' else 'Kırmızı takım')+' · gerçek kart yerleştirme · yavaş gösterim',font=font(18),fill='#adc6dc')
 return im
b('ally',3).resize((800,336)).save('proof.webp',quality=79,method=6)
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x404','-r','10','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','M2_Sahaya_Giris_Onizleme.mp4']
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
 for t in ['ally','enemy']:
  for i in range(17):
   row=b(t,i).tobytes()
   for j in range(3 if i<=6 else 1):p.stdin.write(row)
 p.stdin.close()
 assert p.wait()==0
