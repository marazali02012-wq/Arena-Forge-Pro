from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def board(team,i):
 b=Image.new('RGB',(960,398),'#111b2b');d=ImageDraw.Draw(b)
 d.text((18,12),'M2 Ağır Zırhlı · Normal kalkan vuruşu',font=font(29),fill='#f0f7fc')
 d.text((18,63),'ÖNCE · ORTAK DARBE',font=font(19),fill='#becbdc')
 d.text((492,63),'SONRA · HACİMLİ KALKAN TEMASI',font=font(19),fill='#8ddcf4')
 for x,f in [(18,'prev-old'),(492,'prev-new')]:
  im=Image.open(Path(f,f'{team}-{i}.png')).convert('RGB')
  b.paste(im.resize((450,244),Image.Resampling.LANCZOS),(x,91))
 d.text((18,350),('Mavi' if team=='ally' else 'Kırmızı')+' takım · gerçek oyun testi · yavaş gösterim',font=font(18),fill='#b5cadc')
 return b
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x398','-r','9','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart','M2_Normal_Kalkan_Onizleme.mp4']
board('ally',47).resize((800,332)).save('proof.webp',quality=78,method=6)
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
 for team in ['ally','enemy']:
  for i in range(40,58):
   f=board(team,i).tobytes()
   for _ in range(3 if 44<=i<=50 else 1):p.stdin.write(f)
 p.stdin.close()
 assert p.wait()==0
