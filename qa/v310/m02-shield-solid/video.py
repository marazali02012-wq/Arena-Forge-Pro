from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess
def f(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def make(i,team):
 im=Image.new('RGB',(960,397),'#111c29');d=ImageDraw.Draw(im)
 d.text((18,10),'M2 Ağır Zırhlı · Çelik Siper',font=f(31),fill='#edf5ff')
 d.text((18,61),'ÖNCE · YASSI EFEKT',font=f(20),fill='#c6d5e5')
 d.text((492,61),'SONRA · HACİMLİ ÇELİK DARBESİ',font=f(20),fill='#92dcf7')
 for x,dn in [(18,'old'),(492,'final')]:
  a=Image.open(Path(dn,f'{team}-{i}.png')).convert('RGB')
  im.paste(a.resize((450,244),Image.Resampling.LANCZOS),(x,91))
 d.text((18,357),('Mavi takım' if team=='ally' else 'Kırmızı takım')+' · gerçek temas · yavaş gösterim',font=f(18),fill='#a6c6d8')
 return im
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x398','-r','10','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','M2_Celik_Siper_Onizleme.mp4']
make(21,'ally').resize((800,330)).save('proof.webp',quality=77,method=6)
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
 for t in ['ally','enemy']:
  for i in range(17,32):
   im=Image.new('RGB',(960,398),'#111c29');im.paste(make(i,t),(0,0));raw=im.tobytes()
   for j in range(3 if 19<=i<=24 else 1):p.stdin.write(raw)
 p.stdin.close()
 assert p.wait()==0
