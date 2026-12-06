from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
font=ImageFont.truetype('DejaVuSans-Bold.ttf',16)
def pick(group,want,i,v):
 d=Path(f'{group}-{v}')
 return Image.open(next(d.glob(f'*{want}-{i}.png'))).convert('RGB')
def label(im,pos,s):
 d=ImageDraw.Draw(im);d.text(pos,s,fill=(252,230,196),font=font)
for group,want,steps in [('normal','740-dual',[12,22,54,72,204,212,276,294]),('low','800-motion',[12,22,54,72,114,134])]:
 board=Image.new('RGB',(1000,44+len(steps)*139),(12,16,24))
 label(board,(15,10),f'KOR YEMINI | {group.upper()} | Once (sol) / Sonra (sag) | gercek oyun')
 for j,i in enumerate(steps):
  for n,v in enumerate(('old','new')):
   im=pick(group,want,i,v)
   w,h=im.size
   rect=(int(w*.24),int(h*.16),int(w*.76),int(h*.52))
   im=im.crop(rect);im.thumbnail((495,118))
   board.paste(im,(n*500,43+j*139))
  label(board,(8,160+j*139),f'{(i+1)*.04:.2f} sn')
 board.save(group.upper()+'.webp',quality=90,method=6)
Path('clip').mkdir(exist_ok=True)
paths=sorted(Path('normal-old').glob('*740-dual-*.png'),key=lambda p:int(p.stem.rsplit('-',1)[1]))
for j,p in enumerate(paths):
 i=int(p.stem.rsplit('-',1)[1]);im=Image.new('RGB',(1280,368),(12,16,24))
 for n,v in enumerate(('old','new')):
  f=pick('normal','740-dual',i,v)
  w,h=f.size
  # Exact game frame, cropped equally on both sides for readability on phones.
  l,r=int(w*.235),int(w*.775);t=int(h*.10);bt=t+round((r-l)*312/640)
  f=f.crop((l,t,r,bt)).resize((640,312),Image.Resampling.LANCZOS);im.paste(f,(640*n,38))
  label(im,(12+640*n,10),f'{"ONCE" if n==0 else "SONRA"} | Kor Yemini')
 label(im,(14,349),f'Gercek oyun kaydi (yakin) / {(i+1)*.04:.2f} sn')
 im.save(f'clip/{j:03}.png')
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','12.5','-i','clip/%03d.png','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart','Kor-Yemini-onizleme.mp4'],check=True)
