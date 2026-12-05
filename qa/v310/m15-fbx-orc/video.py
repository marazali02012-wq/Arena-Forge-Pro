from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess,sys
folder=Path(sys.argv[1]); out=Path(sys.argv[2]); width,height=800,384
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def frame(d,key,i):
 return Image.open(folder/d/'motion'/key/f'{i:04}.jpg').convert('RGB')
def label(im,text):
 ImageDraw.Draw(im).text((13,4),text,fill='#f4ebe2',font=font);return im
def phone(d,key,i,text):
 a=frame(d,key,i);w=int(key[:3]);im=Image.new('RGB',(width,height),'#19151c')
 im.paste(a.resize((w,360),Image.Resampling.LANCZOS),((width-w)//2,24));return label(im,text)
cases=[('before-normal','final-normal','740-ally-0-same','Mavi / Normal balta vuruşu',range(25,54),False),
       ('before','final','740-ally-0-same','Mavi / Omuz Darbesi',range(0,37),True),
       ('before','final','800-enemy-1-same','Kırmızı / Omuz Darbesi',range(0,37),True)]
with subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{width}x{height}','-r','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as p:
 for old,new,key,title,ticks,alt in cases:
  for d,phase in [(old,'Önce'),(new,'Sonra')]:
   for i in ticks:p.stdin.write(phone(d,key,i,f'M15   •   {title}   •   {phase}   •   Normal hız').tobytes())
 for old,new,key,title,ticks,alt in cases:
  sel=range(11,27) if alt else range(28,46)
  w=int(key[:3]); ox,oy=(339,55) if w==740 else (467,125)
  for i in sel:
   im=Image.new('RGB',(width,height),'#19151c'); label(im,f'{title}   •   Solda önce, sağda sonra   •   0,5×')
   for j,d in enumerate((old,new)):
    a=frame(d,key,i); k=a.width/w
    crop=tuple(round(z*k) for z in (ox-96,max(0,oy-34),ox+96,oy+103))
    tile=a.crop(crop); tile.thumbnail((390,360))
    tile=tile.resize((380,round(380*tile.height/tile.width)),Image.Resampling.LANCZOS)
    im.paste(tile,(10+j*400,30))
   for _ in range(2):p.stdin.write(im.tobytes())
 p.stdin.close();assert p.wait()==0
