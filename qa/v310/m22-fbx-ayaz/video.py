from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys
root=Path('/tmp');dst=Path(sys.argv[1]);W,H=800,384
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
D='740-ally-0-same'
def frame(r,i):
 return Image.open(root/r/'motion'/D/f'{i:04}.jpg').convert('RGB')
def caption(im,text):ImageDraw.Draw(im).text((15,4),text,font=ft,fill='#e5f3ff')
def pair(old,new,i,label):
 im=Image.new('RGB',(W,H),'#16202a');caption(im,label)
 for j,d in enumerate((old,new)):
  a=frame(d,i);z=a.width/740
  b=a.crop(tuple(round(v*z) for v in (147,31,433,184)))
  b=b.resize((378,round(b.height*378/b.width)),Image.Resampling.LANCZOS)
  x=12+j*396
  im.paste(b,(x,45));ImageDraw.Draw(im).text((x,279),('Önce','Sonra')[j],font=small,fill='#d9e7fa')
 return im
bins=['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart',str(dst)]
with subprocess.Popen(bins,stdin=subprocess.PIPE) as p:
 for base,new,desc in [('m22-stock','m22-v2-natural','Ayaz Kabuğu: kalkan hazırlığı'),('m22-break','m22-v2-break','Ayaz Kabuğu: hasarla kırılma')]:
  for r,sub in [(base,'Önce'),(new,'Sonra')]:
   for i in range(4,51):
    im=Image.new('RGB',(W,H),'#16202a');caption(im,f'M22 · {desc} · {sub} · Normal hız')
    im.paste(frame(r,i).resize((740,360)),(30,23))
    p.stdin.write(im.tobytes())
  for i in range(5,38):
   im=pair(base,new,i,f'M22 · {desc} · 0,5×')
   for _ in range(2):p.stdin.write(im.tobytes())
 p.stdin.close();assert p.wait()==0
for i in (12,17,20,22,25,28):
 pair('m22-break','m22-v2-break',i,f'M22 · Hasarla kırılma · Kare {i}').save(dst.parent/f'm22-audit-{i:02}.jpg',quality=87)
