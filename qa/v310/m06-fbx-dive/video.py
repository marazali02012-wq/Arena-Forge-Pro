from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess
ft=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
N={'normal':'Normal hava vuruşu','dive':'Bulut Dalışı'}
def shot(k,v,i):
 f=f'm06-{v}-normal/ally-{i}.png' if k=='normal' else f'm06-fast-{v}/motion/ally/{i:04d}.jpg'
 return Image.open(f).convert('RGB')
def full(k,v,i):
 z=Image.new('RGB',(800,372),'#121923');d=ImageDraw.Draw(z)
 a=shot(k,v,i);z.paste(a.crop((0,0,a.width,228)),((800-a.width)//2,59))
 d.text((16,12),f'M6 Bulut Dalgıcı · {N[k]} · '+('ÖNCE' if v=='before' else 'SONRA · FBX'),font=ft(21),fill='#f6eadb')
 d.text((16,316),'Gerçek oyun kaydı · Telefon ölçeğinde saha · Normal hız',font=ft(15),fill='#b8c8d2')
 return z
def close(k,i):
 z=Image.new('RGB',(800,340),'#121923');d=ImageDraw.Draw(z)
 d.text((16,11),N[k]+' · Yakın ve yavaş karşılaştırma',font=ft(22),fill='#f6eadb')
 for j,v in enumerate(['before','after']):
  x=12+396*j
  d.text((x,52),'ÖNCE' if j==0 else 'SONRA · FBX',font=ft(18),fill='#bfd6e0')
  a=shot(k,v,i).crop((265,55,554,176));z.paste(a.resize((380,160),Image.Resampling.LANCZOS),(x,78))
 d.text((12,285),'Dalışta aynı süre, aynı isabet ve temas efekti',font=ft(15),fill='#b8c8d2')
 return z
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','800x372','-r','25','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart','m06-onizleme.mp4']
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as a:
 for k in ('normal','dive'):
  for v in ('before','after'):
   for ix in (range(0,24) if k=='normal' else range(0,41)):
    a.stdin.write(full(k,v,ix).tobytes())
 for k,indices in [('normal',range(0,13)),('dive',range(7,37))]:
  for ix in indices:
   z=Image.new('RGB',(800,372),'#121923');z.paste(close(k,ix),(0,8));b=z.tobytes()
   for _ in range(3):a.stdin.write(b)
 a.stdin.close();assert a.wait()==0
proof=Image.new('RGB',(800,630),'#121923')
for j,(k,i) in enumerate([('normal',3),('dive',21)]):
 proof.paste(close(k,i).crop((0,0,800,315)),(0,315*j))
proof.save(Path(__file__).with_name('proof.webp'),quality=83,method=6)
