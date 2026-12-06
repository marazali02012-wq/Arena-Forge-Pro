import sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
H=Path(sys.argv[1]).resolve();D=H/'film';D.mkdir(exist_ok=True)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
still=Image.new('RGB',(800,660),(16,24,29));ss=ImageDraw.Draw(still);n=0
for i,case in enumerate(('740-0-ally-full','800-1-enemy-full')):
 team=('Mavi','Kırmızı')[i]
 for k in range(2,54):
  a=Image.new('RGB',(1100,298),(16,24,29));d=ImageDraw.Draw(a)
  for j,m in enumerate(('stock','movie-new')):
   x=Image.open(H/m/case/f'{k:04d}.jpg')
   box=(141,10,710,254) if i==0 else (394,41,963,285)
   src=x.crop(box).resize((550,236),Image.Resampling.LANCZOS)
   a.paste(src,(550*j,26))
   m=('ÖNCE','ADAY')[j]
   d.text((550*j+12,3),m,font=F,fill=(240,232,181))
   if k in (12,24):
    r=i*2+(k==24);p=src.resize((400,172),Image.Resampling.LANCZOS)
    still.paste(p.crop((0,4,400,139)),(400*j,r*165+26))
    ss.text((400*j+9,r*165+3),team+' · '+('Asa hazırlığı' if k==12 else 'İyileştirme')+' · '+m,font=F,fill=(245,236,195))
  label=('Asa hazırlığı' if k<21 else 'Yalnız gerçekten iyileşen dostlara ışık' if k<37 else 'Işık söner')
  d.text((13,272),team+' · M43 Işık Şifacısı · '+label,font=F,fill=(241,235,191))
  a.save(D/f'{n:04d}.jpg',quality=92);n+=1
still.resize((740,610),Image.Resampling.LANCZOS).save(H/'IMPACT.jpg',quality=78,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(D/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(H/'Arena_M43_Ilk_Isik.mp4')],check=True)
