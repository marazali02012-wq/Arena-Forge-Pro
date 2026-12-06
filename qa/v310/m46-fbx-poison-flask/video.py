import sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
H=Path(sys.argv[1]).resolve();D=H/'film';D.mkdir(exist_ok=True)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
ss=Image.new('RGB',(800,650),(18,30,23));sd=ImageDraw.Draw(ss);n=0
for i,case in enumerate(('740-0-ally-full','800-1-enemy-full')):
 team=('Mavi','Kırmızı')[i]
 for k in [*range(2,36),*range(36,110,2)]:
  a=Image.new('RGB',(1100,298),(18,30,23));d=ImageDraw.Draw(a)
  for j,m in enumerate(('movie-stock','movie-new')):
   x=Image.open(H/m/case/f'{k:04d}.jpg')
   box=(238,6,784,246) if i==0 else (401,44,947,284)
   src=x.crop(box).resize((550,236),Image.Resampling.LANCZOS)
   a.paste(src,(550*j,26));name=('ÖNCE','ADAY')[j]
   d.text((550*j+12,3),name,font=F,fill=(224,242,210))
   if k in (16,40):
    row=i*2+(k==40);p=src.resize((400,172),Image.Resampling.LANCZOS)
    ss.paste(p.crop((0,8,400,144)),(400*j,row*162+24))
    sd.text((400*j+7,row*162+3),team+' · '+('Şişe uçuşu' if k==16 else 'Zehir izi')+' · '+name,font=F,fill=(224,242,210))
  label=('Atışa hazırlık' if k<11 else 'Tek zehir şişesi' if k<21 else 'Yalnız isabet alan hedef zehirlenir' if k<97 else 'Zehir söner')
  d.text((13,272),team+' · M46 Zehirci · '+label,font=F,fill=(226,240,217))
  a.save(D/f'{n:04d}.jpg',quality=92);n+=1
ss.resize((740,601),Image.Resampling.LANCZOS).save(H/'IMPACT.jpg',quality=77,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(D/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(H/'Arena_M46_Zehir_Sisesi.mp4')],check=True)
