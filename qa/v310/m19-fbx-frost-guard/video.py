from pathlib import Path
import subprocess,sys
from PIL import Image,ImageDraw,ImageFont
root=Path('/tmp')
out=Path(sys.argv[1])
W,H=800,384
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def frame(who,key,i):return Image.open(root/f'm19-{who}-movie'/'motion'/key/f'{i:04}.jpg').convert('RGB')
def text(im,s):ImageDraw.Draw(im).text((13,3),s,font=font,fill='#eafbff')
cases=[('740-ally-0-same','Mavi',740,(179,24,414,146)),('800-enemy-1-same','Kırmızı',800,(389,62,644,200))]
with subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as p:
 import json
 q=json.loads((root/'m19-final-basic'/'results.json').read_text())[0]['trace']
 impact=next(i for i,x in enumerate(q) if x['normal'])
 box=(225,23,395,144);key='740-ally-0-same'
 for i in range(max(0,impact-6),impact+13):
  a=Image.new('RGB',(W,H),'#141a20');text(a,'M19 Normal tek el · Solda önce / sağda sonra · 0,5×')
  for j,d in enumerate(('base','final')):
   im=Image.open(root/f'm19-{d}-basic'/'motion'/key/f'{i:04}.jpg').convert('RGB');z=im.width/740
   im=im.crop(tuple(round(v*z) for v in box));a.paste(im.resize((374,round(im.height*374/im.width))),(12+j*396,39))
  for _ in range(2):p.stdin.write(a.tobytes())
 for key,team,w,box in cases:
  for d,caption in [('base','Önce'),('final','Sonra')]:
   for i in range(4,37):
    a=Image.new('RGB',(W,H),'#141a20');a.paste(frame(d,key,i).resize((w,360)),((W-w)//2,22));text(a,f'M19 Buz Siperi · {team} · {caption}');p.stdin.write(a.tobytes())
  for i in range(6,33):
   a=Image.new('RGB',(W,H),'#141a20');text(a,f'M19 Buz Siperi · {team} · Solda önce / sağda sonra · 0,5×')
   for j,d in enumerate(('base','final')):
    im=frame(d,key,i);z=im.width/w;im=im.crop(tuple(round(v*z) for v in box))
    a.paste(im.resize((374,round(im.height*374/im.width))), (12+j*396,39))
   for _ in range(2):p.stdin.write(a.tobytes())
 for i in range(111,133):
  key,team,w,box=cases[0]
  a=Image.new('RGB',(W,H),'#141a20');a.paste(frame('final',key,i).resize((w,360)),((W-w)//2,22));text(a,'M19 Buz Siperi · 4 saniye sonunda doğal çatlama / kaybolma');p.stdin.write(a.tobytes())
 for i in range(19,37):
  a=Image.new('RGB',(W,H),'#141a20');text(a,'M19 Erken kırılma · Solda önce / sağda sonra · 0,5×')
  key='740-ally-0-same';box=(194,16,414,150)
  for j,d in enumerate(('base','final')):
   im=Image.open(root/f'm19-{d}-breakmovie'/'motion'/key/f'{i:04}.jpg').convert('RGB');z=im.width/740
   im=im.crop(tuple(round(v*z) for v in box));a.paste(im.resize((374,round(im.height*374/im.width))),(12+j*396,39))
  for _ in range(2):p.stdin.write(a.tobytes())
 p.stdin.close();assert p.wait()==0
