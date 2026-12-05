from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess
def ft(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def make(t,i):
 im=Image.new('RGB',(960,347),'#111b26');d=ImageDraw.Draw(im)
 d.text((18,13),'M4 Sıçrayan Koçbaşı · İniş',font=ft(31),fill='#f5f6fa')
 d.text((18,63),'ÖNCE · DÜZ HALKA',font=ft(20),fill='#cdd9e2')
 d.text((492,63),'SONRA · ÇATLAYAN ZEMİN',font=ft(20),fill='#f4d6a3')
 for x,p in [(18,'old'),(492,'polished')]:
  a=Image.open(Path(p,f'{t}-{i}.png')).convert('RGB').crop((95,23,345,146))
  im.paste(a.resize((448,220),Image.Resampling.LANCZOS),(x,92))
 d.text((18,324),('Mavi' if t=='ally' else 'Kırmızı')+' takım · gerçek oyun anı · yavaş gösterim',font=ft(16),fill='#b1c7d8')
 return im
make('ally',27).resize((840,304)).save('proof.webp',quality=79,method=6)
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x348','-r','11','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','M4_Kocbasi_Inisi_Onizleme.mp4']
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
 for team in ('ally','enemy'):
  for i in range(18,40):
   a=Image.new('RGB',(960,348),'#111b26');a.paste(make(team,i),(0,0));v=a.tobytes()
   for j in range(3 if 25<=i<=31 else 1):p.stdin.write(v)
 p.stdin.close()
 assert p.wait()==0
