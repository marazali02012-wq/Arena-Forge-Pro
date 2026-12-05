from pathlib import Path
import subprocess,json,sys
from PIL import Image,ImageDraw,ImageFont
root=Path('/tmp')
out=Path(sys.argv[1])
W,H=800,384
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def image(directory,key,index):
 return Image.open(root/directory/'motion'/key/f'{index:04}.jpg').convert('RGB')
def text(im,t,x=14,y=3): ImageDraw.Draw(im).text((x,y),t,font=font,fill='#eff9fd')
pairs=[
 ('m18-before','m18-v3','740-ally-0-same','Mavi · Kar Hattı',740,range(3,34),range(9,29),(177,22,420,145)),
 ('m18-before','m18-v3','800-enemy-1-same','Kırmızı · Kar Hattı',800,range(3,34),range(9,29),(400,53,636,193))
]
k='740-ally-0-same'
trace=next(q['trace'] for q in json.loads((root/'m18-final-normal'/'results.json').read_text()) if q['label']==k)
a=next(i for i,x in enumerate(trace) if x['normal'])
pairs.insert(0,('m18-base-normal','m18-final-normal',k,'Mavi · Normal kılıç',740,range(max(0,a-3),a+17),range(a,a+13),(244,23,407,138)))
with subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as p:
 for before,after,k,label,w,normal,slow,box in pairs:
  for directory,stamp in ((before,'Önce'),(after,'Sonra')):
   for i in normal:
    im=Image.new('RGB',(W,H),'#141a20')
    im.paste(image(directory,k,i).resize((w,360),Image.Resampling.LANCZOS),((W-w)//2,24));text(im,f'M18  ·  {label}  ·  {stamp}  ·  Normal hız');p.stdin.write(im.tobytes())
  for i in slow:
   im=Image.new('RGB',(W,H),'#141a20')
   text(im,f'{label}  ·  Önce / Sonra  ·  0,5×')
   for j,d in enumerate((before,after)):
    tile=image(d,k,i);z=tile.width/w
    tile=tile.crop(tuple(round(v*z) for v in box))
    tile=tile.resize((374,round(tile.height*374/tile.width)),Image.Resampling.LANCZOS)
    im.paste(tile,(12+j*396,38))
   for _ in range(2):p.stdin.write(im.tobytes())
 p.stdin.close();assert p.wait()==0
