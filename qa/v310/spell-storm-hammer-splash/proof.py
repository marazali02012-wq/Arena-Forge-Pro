from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
font=ImageFont.truetype('DejaVuSans-Bold.ttf',17)
def label(im,xy,s):
 ImageDraw.Draw(im).text(xy,s,font=font,fill=(251,229,194))
def path(g,v,i):
 return next(Path(f'{g}-{v}').glob(f'*preview-{i}.png'))
def crop(g,v,i,w,h):
 im=Image.open(path(g,v,i)).convert('RGB');x,y=im.size
 dx=int(.54*x);dy=round(dx*h/w)
 return im.crop((int(.23*x),int(.095*y),int(.23*x)+dx,int(.095*y)+dy)).resize((w,h),Image.Resampling.LANCZOS)
for g in ('normal','low'):
 ticks=[3,8,11,16,21,36]
 board=Image.new('RGB',(1000,44+len(ticks)*231),(11,15,22))
 label(board,(14,11),f'FIRTINA TOKMAGI | {g.upper()} | GERCEK OYUN | Once / Sonra')
 for j,i in enumerate(ticks):
  for n,v in enumerate(('old','new')):board.paste(crop(g,v,i,490,200),(n*500,44+j*231))
  label(board,(10,244+j*231),f'{(i+1)*.04:.2f} sn')
 board.save(g.upper()+'.webp',quality=89,method=6)
Path('clip').mkdir(exist_ok=True)
paths=sorted(Path('normal-old').glob('*preview-*.png'),key=lambda p:int(p.stem.rsplit('-',1)[1]))
ticks=[int(p.stem.rsplit('-',1)[1]) for p in paths]
# Half-speed close-up: keep the available native samples, visibly annotate motor time.
for j,i in enumerate(ticks):
 im=Image.new('RGB',(1280,368),(12,16,24))
 for n,v in enumerate(('old','new')):
  im.paste(crop('normal',v,i,640,308),(640*n,36))
  label(im,(12+640*n,9),f'{"ONCE" if n==0 else "SONRA"} | Firtina Tokmagi')
 label(im,(14,347),f'Gercek oyun / yakin cekim / {(i+1)*.04:.2f} sn')
 im.save(f'clip/{j:03}.png')
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','12.5','-i','clip/%03d.png','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart','Firtina-Tokmagi.mp4'],check=True)
