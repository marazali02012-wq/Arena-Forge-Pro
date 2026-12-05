from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def source(kind,side,version,i):
 f=f'm05-clean-{version}' if kind=='normal' else f'm05-{version}-{kind}'
 return Image.open(f'{f}/{side}-{i}.png').convert('RGB')
names={'normal':'Normal hançer','special':'Rüzgâr Kesiği'}
def full(kind,side,version,i):
 a=source(kind,side,version,i)
 b=Image.new('RGB',(800,426),'#111923');b.paste(a.crop((0,0,a.width,236)),((800-a.width)//2,65));d=ImageDraw.Draw(b)
 title='ÖNCE' if version=='before' else 'SONRA · FBX'
 d.text((14,11),f'M5 Alize Bıçaklı  |  {names[kind]}  |  {title}',font=font(20),fill='#f8ebda')
 d.text((14,329),'Gerçek oyun kaydı · Telefon ölçeğinde savaş sahası · Normal hız',font=font(13),fill='#bbccd6')
 return b
def close(kind,side,i):
 b=Image.new('RGB',(800,426),'#111923');d=ImageDraw.Draw(b)
 d.text((14,9),f'{names[kind]}  |  Yakın ve yavaş karşılaştırma',font=font(22),fill='#f8ebda')
 w=740 if side=='ally' else 800
 for j,v in enumerate(('before','v2')):
  x=12+j*396
  d.text((x,50),'ÖNCE' if j==0 else 'SONRA · FBX',font=font(17),fill='#dce7ee')
  a=source(kind,side,v,i);left=int(w*.365);r=a.crop((left,66,left+222,187))
  b.paste(r.resize((384,210),Image.Resampling.LANCZOS),(x,80))
 d.text((12,345),'Kayıt: kontrollü yerel savaş · Android cihaz testi değil',font=font(15),fill='#c4d0db')
 return b
out='m05-onizleme.mp4'
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','800x426','-r','25','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
 for kind,side in [('normal','ally'),('special','enemy')]:
  for v in ['before','v2']:
   for i in range(26 if kind=='normal' else 31):
    p.stdin.write(full(kind,side,v,i).tobytes())
 for kind,side in [('normal','ally'),('special','enemy')]:
  for i in (range(0,22) if kind=='normal' else range(3,26)):
   b=close(kind,side,i).tobytes()
   for _ in range(3):p.stdin.write(b)
 p.stdin.close();assert p.wait()==0
proof=Image.new('RGB',(800,630),'#111923')
for j,(k,side,i) in enumerate([('normal','ally',3),('special','enemy',13)]):
 proof.paste(close(k,side,i).crop((0,0,800,315)),(0,j*315))
proof.save(Path(__file__).with_name('proof.webp'),quality=83,method=6)
