from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys,subprocess
D=Path(__file__).resolve().parent
def ft(n):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def frame(i):
 im=Image.new('RGB',(900,365),'#121e2d');d=ImageDraw.Draw(im)
 d.text((20,13),'M1 Kılıçlı Asker · Ölüm anı',font=ft(31),fill='#e8f5fb')
 for x,folder,title,c in [(20,'prev-old','ÖNCE · YERE DÜŞEN MİNYON','#c9d8e9'),(460,'prev-new','SONRA · MİNYONA ÖZEL TAŞ','#89e1f6')]:
  d.text((x,65),title,font=ft(20),fill=c)
  a=Image.open(D/folder/f'{i:03}.png').convert('RGB')
  a=a.resize((420,242),Image.Resampling.LANCZOS)
  im.paste(a,(x,101))
 d.text((20,347),'Gerçek oyun testi · aynı ölüm noktası · yavaş gösterim',font=ft(13),fill='#a9c3d5')
 return im
q=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','900x366','-r','10','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(D/'M1_Mezar_Tasi_Oyun_Ici.mp4')]
frame(7).save(D/'proof.webp',quality=81,method=6)
with subprocess.Popen(q,stdin=subprocess.PIPE) as p:
 for i in range(25):
  a=Image.new('RGB',(900,366),'#121e2d');a.paste(frame(i),(0,0))
  b=a.tobytes()
  for j in range(5 if i in (1,7,21) else 1):p.stdin.write(b)
 p.stdin.close()
 assert p.wait()==0
