import sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
H=Path(sys.argv[1]).resolve();D=H/'film';D.mkdir(exist_ok=True)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
still=Image.new('RGB',(800,660),(14,22,37));ss=ImageDraw.Draw(still);n=0
for i,case in enumerate(('740-0-ally-full','800-1-enemy-full')):
 team=('Mavi','Kırmızı')[i]
 for k in [*range(4,40),*range(40,106,2)]:
  a=Image.new('RGB',(1100,298),(14,22,37));d=ImageDraw.Draw(a)
  for j,m in enumerate(('stock','new')):
   x=Image.open(H/f'movie-{m}'/case/f'{k:04d}.jpg')
   box=(238,10,775,243) if i==0 else (392,53,929,286)
   src=x.crop(box).resize((550,239),Image.Resampling.LANCZOS)
   a.paste(src,(550*j,27))
   m=('ÖNCE','ADAY')[j]
   d.text((550*j+12,3),m,font=F,fill=(229,215,252))
   if k in (25,58):
    r=i*2+(k==58);p=src.resize((400,174),Image.Resampling.LANCZOS)
    still.paste(p.crop((0,11,400,146)),(400*j,r*165+26))
    ss.text((400*j+9,r*165+3),team+' · '+('Darbe' if k==25 else 'Aktif zayıflatma')+' · '+m,font=F,fill=(230,223,251))
  label=('Hazırlık' if k<14 else 'Tek gölge küresi' if k<24 else 'Gerçek darbe' if k<32 else 'Saldırı yavaşlar, hedef kırılgan' if k<99 else 'Zayıflatma söner')
  d.text((13,272),team+' · M42 Gece Büyücüsü · '+label,font=F,fill=(229,215,252))
  a.save(D/f'{n:04d}.jpg',quality=93);n+=1
still.resize((740,610),Image.Resampling.LANCZOS).save(H/'IMPACT.jpg',quality=79,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(D/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(H/'Arena_M42_Kesilen_Soluk.mp4')],check=True)
