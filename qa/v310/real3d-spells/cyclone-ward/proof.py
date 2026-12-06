from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import subprocess
f='/usr/share/fonts/truetype/dejavu/DejaVuSans'
title=ImageFont.truetype(f+'-Bold.ttf',20);label=ImageFont.truetype(f+'.ttf',14)
def frames(d,k):return {int(p.stem.rsplit('-',1)[1]):p for p in Path(d).glob(k+'-*.png')}
def field(p):
 with Image.open(p) as im:return im.convert('RGB').resize((720,350),Image.Resampling.LANCZOS)
for i,name,key in [(0,'NORMAL','ally-1-4-740-preview'),(1,'DÜŞÜK','enemy-2-7-800-preview')]:
 a,b=frames(f'old-{i}',key),frames(f'v4-{i}',key)
 assert sorted(a)==sorted(b)==list(range(0,58,2)),(i,len(a),len(b))
 d=Path(f'clip-{i}');d.mkdir(exist_ok=True)
 for j,k in enumerate(sorted(a)):
  c=Image.new('RGB',(720,792),'#131826');p=ImageDraw.Draw(c)
  p.text((15,7),f'FIRTINA SİPERİ  ·  {name} GRAFİK',font=title,fill='#eef5ff')
  p.text((15,42),'ÖNCE  /  YAVAŞ ÇEKİM',font=label,fill='#d7dbe4')
  p.text((15,417),'SONRA  /  3B FIRTINA SİPERİ',font=label,fill='#d1efff')
  p.text((483,42),f'Sv{4 if i==0 else 7}  ·  {(k+1)*.04:.2f} sn',font=label,fill='#fae5a4')
  c.paste(field(a[k]),(0,62));c.paste(field(b[k]),(0,438));c.save(d/f'{j:03}.png')
 board=Image.new('RGB',(1050,394),'#131826');p=ImageDraw.Draw(board)
 for j,k in enumerate((6,22,44)):
  for row,m in enumerate((a,b)):
   cut=(0,55,350,230) if i==0 else (370,41,720,216)
   z=field(m[k]).crop(cut)
   p.text((j*350+7,row*197+3),f'{["ÖNCE","SONRA"][row]}  ·  {(k+1)*.04:.2f} sn',font=label,fill='#daefff')
   board.paste(z,(j*350,row*197+22))
 board.save(['NORMAL','LOW'][i]+'.webp',quality=85)
 subprocess.run(['ffmpeg','-v','error','-y','-framerate','7.5','-i',str(d/'%03d.png'),'-vf','fps=15,format=yuv420p','-threads','2','-c:v','libx264','-crf','21',str(d/'part.mp4')],check=True)
Path('video-list.txt').write_text("file 'clip-0/part.mp4'\nfile 'clip-1/part.mp4'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','video-list.txt','-c','copy','-movflags','+faststart','Firtina-Siperi-once-sonra.mp4'],check=True)
