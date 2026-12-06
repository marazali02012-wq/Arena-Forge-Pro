from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
font=ImageFont.truetype('DejaVuSans-Bold.ttf',17)
def label(im,xy,s):
 ImageDraw.Draw(im).text(xy,s,font=font,fill=(251,229,194))
def crop(g,v,i,w,h):
 p=next(Path(f'{g}-{v}').glob(f'*preview-{i}.png'))
 im=Image.open(p).convert('RGB');x,y=im.size
 dx=int(.66*x);dy=round(dx*h/w)
 l=int((.04 if g=='normal' else .30)*x);t=int(.067*y)
 return im.crop((l,t,l+dx,t+dy)).resize((w,h),Image.Resampling.LANCZOS)
for g in ('normal','low'):
 ticks=[3,7,9,12,17,21,28]
 board=Image.new('RGB',(1000,45+len(ticks)*205),(11,15,22))
 label(board,(14,11),f'RUZGAR SIPERI | {g.upper()} | Once / Gercek 3B')
 for j,i in enumerate(ticks):
  for n,v in enumerate(('old','new')):board.paste(crop(g,v,i,490,182),(n*500,43+j*205))
  label(board,(9,225+j*205),f'{(i+1)*.04:.2f} sn')
 board.save(g.upper()+'.webp',quality=90,method=6)
Path('clip').mkdir(exist_ok=True)
# Repeat slow-motion excerpt for easier phone inspection; same engine time is labeled in both.
seq=[(i,g) for g,frames in [('normal',range(29)),('low',[3,6,7,9,12,14,17,21,28,36])] for i in frames]
for j,(i,g) in enumerate(seq):
 im=Image.new('RGB',(1280,392),(12,16,24))
 for n,v in enumerate(('old','new')):
  im.paste(crop(g,v,i,640,325),(640*n,35))
  label(im,(12+640*n,9),f'{"ONCE" if n==0 else "GERCEK 3B"} | Ruzgar Siperi')
 label(im,(14,365),f'Gercek oyun / {"DUSUK GRAFIK" if g=="low" else "NORMAL GRAFIK"} / {(i+1)*.04:.2f} sn')
 im.save(f'clip/{j:03}.png')
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','10','-i','clip/%03d.png','-vf','tpad=stop_mode=clone:stop_duration=0.6','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart','Ruzgar-Siperi-gercek-3B.mp4'],check=True)
