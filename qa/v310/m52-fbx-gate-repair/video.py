import sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
H=Path(sys.argv[1]).resolve();D=H/'film';D.mkdir(exist_ok=True)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
S=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
ss=Image.new('RGB',(900,720),(18,30,23));sd=ImageDraw.Draw(ss);n=0
for i,case in enumerate(('740-0-ally-repair','800-1-enemy-full')):
 team=('Mavi','Kırmızı')[i]
 for k in [*range(2,34),*range(34,70,2)]:
  a=Image.new('RGB',(1100,254),(18,30,23));d=ImageDraw.Draw(a)
  for j,m in enumerate(('film-stock',sys.argv[2] if len(sys.argv)>2 else 'film-new')):
   x=Image.open(H/m/case/f'{k:04d}.jpg')
   box=(0,10,768,243) if i==0 else (292,54,1060,287)
   src=x.crop(box).resize((550,205),Image.Resampling.LANCZOS)
   a.paste(src,(550*j,24));name=('ÖNCE','SONRA')[j]
   d.text((550*j+12,3),name,font=F,fill=(224,242,210))
   key=[11,23,32]
   if k in key:
    row=i*3+key.index(k);p=src.resize((450,168),Image.Resampling.LANCZOS)
    ss.paste(p.crop((0,11,450,111)),(450*j,row*120+20))
    sd.text((450*j+7,row*120+2),team+' · '+('FBX hazırlığı' if k==11 else 'Gerçek onarım veya kalkan' if k==23 else 'Tamir kıvılcımları')+' · '+name,font=S,fill=(224,242,210))
  label=('FBX: tamire hazırlık' if k<19 else ('Portal gerçekten onarılıyor' if i==0 else 'Dosta gerçekten kalkan veriliyor') if k<36 else 'Eski güçlü efekt korunuyor' if k<48 else 'Etki sona eriyor')
  d.text((13,231),team+' · M52 Kapı Ustası · '+label,font=F,fill=(226,240,217))
  a.save(D/f'{n:04d}.jpg',quality=92);n+=1
ss.save(H/'IMPACT.jpg',quality=79,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(D/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(H/'Arena_M52_Kapi_Tamiri.mp4')],check=True)
