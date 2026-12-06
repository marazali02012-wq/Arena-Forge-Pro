import sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
H=Path(sys.argv[1]).resolve();D=H/'film';D.mkdir(exist_ok=True)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
still=Image.new('RGB',(800,660),(22,19,32));ss=ImageDraw.Draw(still);n=0
for i,case in enumerate(('740-0-ally-full','800-1-enemy-summon')):
 team=('Mavi','Kırmızı')[i]
 for k in range(3,56):
  a=Image.new('RGB',(1100,298),(22,19,32));d=ImageDraw.Draw(a)
  for j,m in enumerate(('stock','movie-new')):
   x=Image.open(H/m/case/f'{k:04d}.jpg')
   box=(206,10,775,254) if i==0 else (356,48,925,292)
   src=x.crop(box).resize((550,236),Image.Resampling.LANCZOS)
   a.paste(src,(550*j,26))
   m=('ÖNCE','ADAY')[j]
   d.text((550*j+12,3),m,font=F,fill=(226,217,244))
   if k in (21,31):
    r=i*2+(k==31);p=src.resize((400,172),Image.Resampling.LANCZOS)
    still.paste(p.crop((0,3,400,140)),(400*j,r*165+24))
    ss.text((400*j+9,r*165+3),team+' · '+('Ruh çekimi' if k==21 else 'Gerçek sonuç')+' · '+m,font=F,fill=(232,224,247))
  label=('Gerçek düşüş / hazırlık' if k<16 else 'Ruh mezardan Nekromancı’ya çekilir' if k<25 else ['Yaralı dosta +240 can','Gerçek ruh askeri çağrıldı'][i])
  d.text((13,272),team+' · M44 Nekromancı · '+label,font=F,fill=(230,227,242))
  a.save(D/f'{n:04d}.jpg',quality=92);n+=1
still.resize((740,610),Image.Resampling.LANCZOS).save(H/'IMPACT.jpg',quality=78,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(D/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(H/'Arena_M44_Ruh_Payi.mp4')],check=True)
