from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import subprocess
f='/usr/share/fonts/truetype/dejavu/DejaVuSans'
title=ImageFont.truetype(f+'-Bold.ttf',21);label=ImageFont.truetype(f+'.ttf',15)
def frames(d,k):return {int(p.stem.rsplit('-',1)[1]):p for p in Path(d).glob(k+'-*.png')}
for i,name,key in [(0,'NORMAL','ally-1-1-740-preview'),(1,'DÜŞÜK','enemy-2-7-800-preview')]:
 a,b=frames(f'old-{i}',key),frames(f'new-{i}',key)
 assert sorted(a)==sorted(b)==list(range(0,62,2)),(len(a),len(b))
 d=Path(f'clip-{i}');d.mkdir(exist_ok=True)
 def field(p):
  with Image.open(p) as im:return im.convert('RGB').resize((720,350),Image.Resampling.LANCZOS)
 for j,k in enumerate(sorted(a)):
  c=Image.new('RGB',(720,792),'#111a27');p=ImageDraw.Draw(c)
  p.text((15,7),f'GÖK ZIRHI  ·  {name} GRAFİK',font=title,fill='#ebf4ff')
  p.text((15,40),'ÖNCE  /  YAVAŞ ÇEKİM',font=label,fill='#d7dbe4')
  p.text((15,416),'SONRA  /  3B KRİSTAL ZIRH',font=label,fill='#9defff')
  p.text((489,40),f'Sv{1 if i==0 else 7}  ·  {(k+1)*.04:.2f} sn',font=label,fill='#f1db97')
  c.paste(field(a[k]),(0,62));c.paste(field(b[k]),(0,438));c.save(d/f'{j:03}.png')
 board=Image.new('RGB',(1080,330),'#151e2a');p=ImageDraw.Draw(board)
 for j,k in enumerate((10,30,48)):
  for row,m in enumerate((a,b)):
   cut=(161,41,561,194) if i==0 else (125,72,595,250)
   z=field(m[k]).crop(cut).resize((360,138),Image.Resampling.LANCZOS)
   p.text((j*360+7,row*165+3),f'{["ÖNCE","SONRA"][row]}  ·  {(k+1)*.04:.2f} sn',font=label,fill='#d9f4ff')
   board.paste(z,(j*360,row*165+26))
 board.save(['NORMAL','LOW'][i]+'.webp',quality=84)
 subprocess.run(['ffmpeg','-v','error','-y','-framerate','7.5','-i',str(d/'%03d.png'),'-vf','fps=15,format=yuv420p','-threads','2','-c:v','libx264','-crf','22',str(d/'part.mp4')],check=True)
Path('video-list.txt').write_text("file 'clip-0/part.mp4'\nfile 'clip-1/part.mp4'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','video-list.txt','-c','copy','-movflags','+faststart','Gok-Zirhi-once-sonra.mp4'],check=True)
