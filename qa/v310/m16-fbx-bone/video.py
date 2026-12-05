from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess,sys
out=Path(sys.argv[1])
W,H=800,384
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def frame(root,id,i):return Image.open(Path(root,'motion',id,f'{i:04d}.jpg')).convert('RGB')
def title(im,text):ImageDraw.Draw(im).text((13,3),text,font=font,fill='#f1e9e0')
cases=[
 ('normal-stock','after-normal','740-ally-0-same','Mavi / Kılıç vuruşu',740,range(22,46),range(25,40),(302,59)),
 ('before-death','after-death','ally-2-grave','Mavi / Son Kemik',800,range(6,38),range(13,31),(305,151)),
 ('before-death','after-death','enemy-0-grave','Kırmızı / Son Kemik',740,range(6,38),range(13,31),(431,66)),
]
with subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as p:
 for old,new,id,label,w,wide,close,mid in cases:
  for folder,phase in ((old,'Önce'),(new,'Sonra')):
   for i in wide:
    im=Image.new('RGB',(W,H),'#16161c')
    im.paste(frame(folder,id,i).resize((w,360),Image.Resampling.LANCZOS),((W-w)//2,24))
    title(im,f'M16  •  {label}  •  {phase}  •  Normal hız');p.stdin.write(im.tobytes())
 for old,new,id,label,w,wide,close,mid in cases:
  x,y=mid
  for i in close:
   im=Image.new('RGB',(W,H),'#16161c');title(im,f'{label}  •  Solda önce, sağda sonra  •  0,5×')
   for j,folder in enumerate((old,new)):
    a=frame(folder,id,i);scale=a.width/w
    crop=tuple(round(v*scale) for v in (x-91,max(0,y-35),x+91,y+98))
    a=a.crop(crop);a.thumbnail((376,325),Image.Resampling.LANCZOS)
    a=a.resize((376,round(a.height*376/a.width)),Image.Resampling.LANCZOS)
    im.paste(a,(11+j*397,34))
   for _ in range(2):p.stdin.write(im.tobytes())
 for i in range(12,35):
  im=Image.new('RGB',(W,H),'#16161c');frame0=frame('after-death','ally-1-miss',i)
  im.paste(frame0.resize((740,360),Image.Resampling.LANCZOS),(30,24))
  title(im,'M16  •  Uygun hedef yok: Son Kemik çıkmıyor, mezar beliriyor.')
  p.stdin.write(im.tobytes())
 p.stdin.close();assert p.wait()==0
