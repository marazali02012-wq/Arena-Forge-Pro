from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
ft=ImageFont.truetype('DejaVuSans-Bold.ttf',16)
def cap(im,x,y,s):ImageDraw.Draw(im).text((x,y),s,font=ft,fill=(246,227,195))
def crop(k,v,i,w,h):
 p=next(Path(f'{k}-{v}').glob(f'*preview-{i}.png'));a=Image.open(p).convert('RGB');x,y=a.size
 dx=int(x*.55);dy=round(dx*h/w);l=(x-dx)//2;return a.crop((l,0,l+dx,dy)).resize((w,h),Image.Resampling.LANCZOS)
for g in ('normal','low'):
 ts=[2,4,6,8,10,12,15,18,22];o=Image.new('RGB',(1000,41+len(ts)*221),(12,17,24))
 cap(o,12,9,f'FIRTINA TOKMAGI | {g.upper()} | once / 3B')
 for j,i in enumerate(ts):
  for n,v in enumerate(('old','new')):o.paste(crop(g,v,i,495,197),(n*500,40+j*221))
  cap(o,9,237+j*221,f'{(i+1)*.04:.2f} sn')
 o.save(g.upper()+'.webp',quality=89,method=6)
Path('clip').mkdir(exist_ok=True)
seq=[('normal',i) for i in range(28)]+[('low',i) for i in (2,4,6,8,10,12,15,18,22,28)]
for j,(g,i) in enumerate(seq):
 o=Image.new('RGB',(1280,405),(12,17,24))
 for n,v in enumerate(('old','new')):
  o.paste(crop(g,v,i,640,346),(n*640,34));cap(o,n*640+10,8,'ONCE' if n==0 else 'GERCEK 3B')
 cap(o,13,383,f'Firtina Tokmagi | {g.upper()} | Gercek oyun / {(i+1)*.04:.2f} sn')
 o.save(f'clip/{j:03}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','10','-i','clip/%03d.png','-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart','Firtina-Tokmagi-gercek-3B.mp4'],check=True)
