from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
font=ImageFont.truetype('DejaVuSans-Bold.ttf',18)
def label(img,pos,msg):
 ImageDraw.Draw(img).text(pos,msg,fill=(250,226,190),font=font)
def crop(group,ver,i,w,h):
 p=next(Path(f'{group}-{ver}').glob(f'*-{i}.png'))
 img=Image.open(p).convert('RGB');x,y=img.size
 dx=int(x*.53);dy=round(dx*h/w);l=int(x*.235);t=int(y*.11)
 return img.crop((l,t,l+dx,t+dy)).resize((w,h),Image.Resampling.LANCZOS)
for g,steps in [('normal',[12,22,34,44,56,202,212,284]),('low',[12,22,34,44,56,202,212,284])]:
 board=Image.new('RGB',(1000,40+len(steps)*213),(13,17,25));label(board,(12,8),f'KOR YEMINI | {g.upper()} | Once / Gercek 3B')
 for j,step in enumerate(steps):
  for n,v in enumerate(('old','new')):board.paste(crop(g,v,step,498,191),(500*n,40+j*213))
  label(board,(12,231+j*213),f'{(step+1)*.04:.2f} sn')
 board.save(f'{g.upper()}.webp',quality=89,method=6)
Path('clip').mkdir(exist_ok=True)
frames=sorted(Path('normal-old').glob('*.png'),key=lambda p:int(p.stem.rsplit('-',1)[1]))
seq=[('normal',int(p.stem.rsplit('-',1)[1])) for p in frames]+[('low',i) for i in (12,22,34,56,114,202,212,284)]
for j,(g,i) in enumerate(seq):
 im=Image.new('RGB',(1280,390),(13,17,25))
 for n,v in enumerate(('old','new')):
  im.paste(crop(g,v,i,640,325),(640*n,34));label(im,(12+640*n,8),f'{"ONCE" if n==0 else "GERCEK 3B"} | Kor Yemini')
 label(im,(12,365),f'Gercek oyun | {g.upper()} | {(i+1)*.04:.2f} sn')
 im.save(f'clip/{j:03}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','10','-i','clip/%03d.png','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart','Kor-Yemini-gercek-3B.mp4'],check=True)
