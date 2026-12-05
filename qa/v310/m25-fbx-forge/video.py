from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys
root,out=map(Path,sys.argv[1:]);W,H=800,384
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
def load(which,k,i):
 p=root/which/k/f'{i:04d}.jpg'
 return Image.open(p).convert('RGB')
def title(a,s):ImageDraw.Draw(a).text((15,5),s,font=font,fill='#ffe5bf')
cases=[('740-0-ally-full',740,'Mavi · üst koridor',(115,33,386,155)),('800-1-enemy-full',800,'Kırmızı · orta koridor',(370,57,639,191))]
proof=Image.new('RGB',(800,500),'#211b18');title(proof,'M25 Ocak Kıvılcımı · Solda önce / sağda sonra')
def crop(im,w,box):
 z=im.width/w;d=im.crop(tuple(round(v*z) for v in box))
 return d.resize((370,round(d.height*370/d.width)),Image.Resampling.LANCZOS)
for j,(k,w,t,box) in enumerate(cases):
 for col,which in enumerate(('stock','new')):
  proof.paste(crop(load(which,k,24),w,box),(12+col*400,30+j*237))
proof.save(out.with_suffix('.jpg'),quality=88,optimize=True)
with subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as p:
 for k,w,t,box in cases:
  for which,label in [('stock','Önce'),('new','Sonra')]:
   for i in range(5,49):
    a=Image.new('RGB',(W,H),'#211b18');title(a,f'Ocak Dövücüsü · {t} · {label}')
    a.paste(load(which,k,i).resize((w,360)),((W-w)//2,24));p.stdin.write(a.tobytes())
  for i in range(7,40):
   a=Image.new('RGB',(W,H),'#211b18');title(a,f'{t} · Solda önce / sağda sonra · 0,5×')
   for col,which in enumerate(('stock','new')): a.paste(crop(load(which,k,i),w,box),(12+col*400,48))
   for _ in range(2):p.stdin.write(a.tobytes())
 p.stdin.close();assert p.wait()==0
