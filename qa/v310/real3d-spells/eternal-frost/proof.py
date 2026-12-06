from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
import subprocess
title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
label=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def frame(f):
 with Image.open(f) as i:return i.convert('RGB').resize((720,338),Image.Resampling.LANCZOS)
for i,key,name,native in [(0,'ally-1-1-740-preview','NORMAL',3),(1,'enemy-2-7-800-preview','DÜŞÜK',4)]:
 a,b=[sorted(Path(f'{v}-{i}').glob(key+'-*.jpg')) for v in ['old','new']]
 assert len(a)==len(b)==39,(i,len(a),len(b))
 d=Path(f'clip-{i}');d.mkdir(exist_ok=True)
 for k,(x,y) in enumerate(zip(a,b)):
  im=Image.new('RGB',(720,764),'#131826');p=ImageDraw.Draw(im)
  p.text((15,6),f'SONSUZ AYAZ  ·  {name} GRAFİK  ·  Sv{1 if i==0 else 7}',font=title,fill='#eff6ff')
  p.text((15,39),'ÖNCE  /  YAVAŞ ÇEKİM',font=label,fill='#dfe9f6')
  p.text((15,400),'SONRA  /  3B SONSUZ AYAZ',font=label,fill='#deffdb')
  t=(k+1 if k<20 else k-20+(79 if i else 62)+1)*.04
  p.text((519,39),f'{t:.2f} sn'+(' çözülüş' if k>=20 else ''),font=label,fill='#eae4ad')
  im.paste(frame(x),(0,61));im.paste(frame(y),(0,426));im.save(d/f'{k:03}.png')
 board=Image.new('RGB',(1000,370),'#131826');p=ImageDraw.Draw(board)
 peaks=(11,22,32)
 for j,k in enumerate(peaks):
  for row,l in enumerate((a,b)):
   bounds=(22,48,695,201) if i==0 else (22,106,695,252)
   z=frame(l[k]).crop(bounds).resize((329,143))
   p.text((j*333+6,row*185+8),f'{["Önce","Sonra"][row]}  ·  {(k+1 if k<20 else k-20+(79 if i else 62)+1)*.04:.2f} sn',font=label,fill='#eff5f8')
   board.paste(z,(j*333,row*185+32))
 board.save(['NORMAL','LOW'][i]+'.webp',quality=86)
 subprocess.run(['ffmpeg','-v','error','-y','-framerate','10','-i',str(d/'%03d.png'),'-vf','fps=20,format=yuv420p','-threads','2','-c:v','libx264','-crf','22',str(d/'part.mp4')],check=True)
Path('video-list.txt').write_text("file 'clip-0/part.mp4'\nfile 'clip-1/part.mp4'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','video-list.txt','-c','copy','-movflags','+faststart','Sonsuz-Ayaz-once-sonra.mp4'],check=True)
