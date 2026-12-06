from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
font=ImageFont.truetype('DejaVuSans-Bold.ttf',17)
def label(im,xy,s):ImageDraw.Draw(im).text(xy,s,font=font,fill=(250,228,193))
def crop(g,v,i,w,h):
 a=Image.open(next(Path(f'{g}-{v}').glob(f'*preview-{i}.png'))).convert('RGB');x,y=a.size
 dx=int(x*.61);dy=round(dx*h/w);left=(x-dx)//2
 return a.crop((left,0,left+dx,dy)).resize((w,h),Image.Resampling.LANCZOS)
for g in ('normal','low'):
 steps=(2,5,8,11,14,17,20,27,32,72,94);board=Image.new('RGB',(1000,42+len(steps)*222),(12,16,24))
 label(board,(12,10),f'KIZIL KUYRUK | {g.upper()} | Once / Gercek 3B')
 for j,i in enumerate(steps):
  for n,v in enumerate(('old','new')):board.paste(crop(g,v,i,495,202),(500*n,40+j*222))
  label(board,(12,241+j*222),f'{(i+1)*.04:.2f} sn')
 board.save(g.upper()+'.webp',quality=89,method=6)
Path('clip').mkdir(exist_ok=True)
s=[('normal',i) for i in range(35)]+ [('normal',i) for i in (40,56,72,88,94)]+ [('low',i) for i in (2,5,8,11,14,17,20,24,27,32,40,72,94)]
for j,(g,i) in enumerate(s):
 im=Image.new('RGB',(1280,402),(12,16,24))
 for n,v in enumerate(('old','new')):
  im.paste(crop(g,v,i,640,343),(640*n,35));label(im,(640*n+11,8),'ONCE' if n==0 else 'GERCEK 3B')
 label(im,(13,380),f'Kizil Kuyruk | {g.upper()} | Gercek oyun / {(i+1)*.04:.2f} sn')
 im.save(f'clip/{j:03}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','10','-i','clip/%03d.png','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart','Kizil-Kuyruk-gercek-3B.mp4'],check=True)
