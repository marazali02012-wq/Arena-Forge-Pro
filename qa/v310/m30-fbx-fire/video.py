from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import subprocess,sys
out=Path(sys.argv[1]);root=Path(sys.argv[2]);W,H=800,384
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
cases=[('740-0-ally-full',740,'Mavi · üst şerit',(126,7,449,155)),('800-1-enemy-full',800,'Kırmızı · orta şerit',(328,57,674,217))]
def frame(case,i,d):return Image.open(root/d/case/f'{i:04}.jpg').convert('RGB')
def crop(case,i,d,w,box):
 img=frame(case,i,d);s=img.width/w;j=img.crop(tuple(round(x*s) for x in box))
 return j.resize((371,round(j.height*371/j.width)),Image.Resampling.LANCZOS)
def title(img,text):ImageDraw.Draw(img).text((13,4),text,font=f,fill='#fff1dc')
im=Image.new('RGB',(800,430),'#211c19');title(im,'M30 Ateş Elementali · Solda önce / sağda sonra')
for j,(c,w,n,b) in enumerate(cases):
 for i,d in enumerate(('stock','new')):im.paste(crop(c,21,d,w,b),(12+i*400,27+j*211))
im.save(out.with_suffix('.jpg'),quality=87,optimize=True)
with subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as p:
 for c,w,n,b in cases:
  for d,txt in (('stock','Önce'),('new','Sonra')):
   for i in range(4,43):
    a=Image.new('RGB',(W,H),'#211c19');title(a,f'Alev Dalgası · {n} · {txt}')
    a.paste(frame(c,i,d).resize((w,360)),((W-w)//2,24));p.stdin.write(a.tobytes())
  for i in range(7,39):
   a=Image.new('RGB',(W,H),'#211c19');title(a,f'{n} · Solda önce / sağda sonra · 0,5×')
   for j,d in enumerate(('stock','new')):a.paste(crop(c,i,d,w,b),(12+j*400,49))
   for _ in range(2):p.stdin.write(a.tobytes())
 p.stdin.close();assert p.wait()==0

