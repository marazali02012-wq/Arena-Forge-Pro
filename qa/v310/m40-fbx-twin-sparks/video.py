import sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
H=Path(sys.argv[1]).resolve();D=H/' film'.strip();D.mkdir(exist_ok=True)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',21)
pairs=["740-0-ally-full","740-0-ally-single","800-1-enemy-full","800-1-enemy-single"]
shot=Image.new('RGB',(900,810),(13,25,39));ds=ImageDraw.Draw(shot)
n=0
for i,case in enumerate(pairs):
 for k in range(3,49):
  canvas=Image.new('RGB',(1200,330),(13,25,39));d=ImageDraw.Draw(canvas)
  for j,m in enumerate(['stock','new']):
   x=Image.open(H/f'movie-{m}'/case/f'{k:04d}.jpg')
   box=(250,12,790,250) if i<2 else (365,89,905,327)
   x=x.crop(box)
   canvas.paste(x.resize((600,264),Image.Resampling.LANCZOS),(600*j,37))
   d.text((600*j+15,6),['ÖNCE','ADAY'][j],font=font,fill=(209,239,244))
   if k in (16,21,26):
    r=(16,21,26).index(k)
    src=x.resize((450,198),Image.Resampling.LANCZOS)
    if i==0 or (i==2 and r==1):
     t=r if i<2 else 3
     shot.paste(src.crop((0,18,450,192)),(450*j,202*t+27))
     ds.text((450*j+12,202*t+4),["Mavi","Kırmızı"][i//2]+' · '+['Önce','Aday'][j],font=font,fill=(220,241,252))
  d.text((16,303),["Mavi","Kırmızı"][i//2]+' · M40 Mavi Büyücü · İkiz Kıvılcım · aynı maç adımı'+("  •  Tek hedef" if i%2 else "  •  İki hedef"),font=font,fill=(220,241,252))
  canvas.save(D/f'{n:04d}.jpg',quality=93);n+=1
shot.resize((750,675),Image.Resampling.LANCZOS).save(H/'IMPACT.jpg',quality=76,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(D/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(H/'Arena_M40_Ikiz_Kivilcim.mp4')],check=True)
