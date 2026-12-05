from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess,sys
before,after,out=map(Path,sys.argv[1:4])
width,height=800,388
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
def image(p,n):
 return Image.open(p/f'{n:04}.jpg').convert('RGB')
def label(im,text):
 ImageDraw.Draw(im).text((13,5),text,fill='#F4E9E4',font=font);return im
def phone(p,i,text):
 a=image(p,i);w=round(a.width*360/a.height);r=Image.new('RGB',(width,height),'#14131a')
 r.paste(a.resize((w,360),Image.Resampling.LANCZOS),((width-w)//2,28))
 return label(r,text)
samples=(('740-ally-0-same','Mavi / Üst koridor'),('800-enemy-1-same','Kırmızı / Orta koridor'))
with subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{width}x{height}','-r','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as p:
 for key,side in samples:
  for root,tag in ((before,'Önce'),(after,'Sonra: iki FBX + 3D temas ve işaret')):
   for i in range(72):
    p.stdin.write(phone(root/key,i,f'M10  •  {side}  •  {tag}').tobytes())
 for key,side in samples:
  w=int(key[:3]); x=260 if 'ally' in key else 440
  y=64 if 'ally' in key else 135
  for i in range(9,47):
   r=Image.new('RGB',(width,height),'#14131a'); label(r,f'{side}  •  Yakın çekim  •  Solda önce, sağda sonra  •  0,5×')
   for j,d in enumerate((before,after)):
    a=image(d/key,i); k=a.width/w
    crop=tuple(round(z*k) for z in (x-68,y-37,x+106,y+120))
    r.paste(a.crop(crop).resize((380,343),Image.Resampling.LANCZOS),(10+j*400,34))
   for _ in range(2):p.stdin.write(r.tobytes())
 p.stdin.close();assert p.wait()==0
