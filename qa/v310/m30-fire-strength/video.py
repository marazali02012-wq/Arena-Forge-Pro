from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from math import inf
import subprocess,sys
A,B,C,O=map(Path,sys.argv[1:5]);W,H=1200,374
sets=[(A,'Eski'),(B,'Sönük aday'),(C,'Güçlü aday')]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
cases=[('740-0-ally-full',740,'Mavi · üst şerit',(115,21,437,153)),('800-1-enemy-full',800,'Kırmızı · orta şerit',(320,48,628,235))]
def source(root,case,n,w):return Image.open(root/case/f'{n:04}.jpg').convert('RGB').resize((w,360),Image.Resampling.LANCZOS)
def draw(case,w,name,box,n,zoom):
 im=Image.new('RGB',(W,H),'#1c1713');d=ImageDraw.Draw(im)
 t='Savaş alanı' if not zoom else 'Yakın plan · yarım hız'
 d.text((13,5),f'{name} · {t}',font=F,fill='#fff7e7')
 for i,(root,k) in enumerate(sets):
  d.text((17+i*400,34),k,font=F,fill='#fff1e5')
  s=source(root,case,n,w)
  if zoom:
   s=s.crop(box);ratio=min(372/s.width,270/s.height)
  else:ratio=372/s.width
  s=s.resize((round(s.width*ratio),round(s.height*ratio)),Image.Resampling.LANCZOS)
  im.paste(s,(12+i*400,61))
  if zoom:d.text((17+i*400,337),f'{n/25:.2f} sn',font=F,fill='#e3d9ce')
 return im
board=Image.new('RGB',(1200,591),'#1c1713')
for j,(case,w,name,box) in enumerate(cases):
 im=draw(case,w,name,box,22,1)
 board.paste(im.crop((0,0,1200,291)),(0,j*298))
board.save(O.with_suffix('.jpg'),quality=90,optimize=True)
with subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-threads','2','-movflags','+faststart',str(O)],stdin=subprocess.PIPE) as p:
 for case,w,name,box in cases:
  for zoom,fr in [(False,range(4,46)),(True,range(8,42))]:
   for n in fr:
    frame=draw(case,w,name,box,n,zoom).tobytes()
    for _ in range(2 if zoom else 1):p.stdin.write(frame)
 p.stdin.close();assert p.wait()==0
