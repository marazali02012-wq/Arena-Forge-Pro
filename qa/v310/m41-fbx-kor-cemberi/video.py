import sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
H=Path(sys.argv[1]).resolve();D=H/'film';D.mkdir(exist_ok=True)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
shot=Image.new('RGB',(840,672),(13,25,39));ds=ImageDraw.Draw(shot)
n=0
for i,case in enumerate(['740-0-ally-full','800-1-enemy-full']):
 box=(236,20,780,252) if i==0 else (417,66,961,298)
 for k in range(2,59):
  canvas=Image.new('RGB',(1100,282),(13,25,39));d=ImageDraw.Draw(canvas)
  for j,m in enumerate(['stock','new']):
   x=Image.open(H/f'movie-{m}'/case/f'{k:04d}.jpg')
   assert x.width>box[2],x.size
   src=x.crop(box).resize((550,234),Image.Resampling.LANCZOS)
   canvas.paste(src,(550*j,24))
   d.text((550*j+13,1),['ÖNCE','ADAY'][j],font=font,fill=(237,226,192))
   if k in (28,42):
    r=2*i+(k==42)
    shot.paste(src.resize((420,178),Image.Resampling.LANCZOS).crop((0,14,420,152)),(420*j,r*168+27))
    ds.text((420*j+10,r*168+4),['Mavi','Kırmızı'][i]+' · '+['Uyarı','Patlama'][k==42]+' · '+['Önce','Aday'][j],font=font,fill=(237,226,192))
  label='Hazırlık' if k<13 else 'Tek ateş topu' if k<23 else 'Kor Çemberi: alan uyarısı' if k<40 else 'Patlama ve yanma'
  d.text((13,259),['Mavi takım','Kırmızı takım'][i]+' · M41 Ateş Büyücüsü · '+label,font=font,fill=(229,230,232))
  canvas.save(D/f'{n:04d}.jpg',quality=92);n+=1
shot.resize((740,592),Image.Resampling.LANCZOS).save(H/'IMPACT.jpg',quality=77,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(D/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(H/'Arena_M41_Kor_Cemberi.mp4')],check=True)
