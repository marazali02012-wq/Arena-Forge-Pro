import sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
H=Path(sys.argv[1]).resolve();D=H/'film';D.mkdir(exist_ok=True)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
S=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
ss=Image.new('RGB',(900,720),(18,30,23));sd=ImageDraw.Draw(ss);n=0
for i,case in enumerate(('740-0-ally-full','800-1-enemy-full')):
 team=('Mavi','Kırmızı')[i]
 for k in [*range(2,37),*range(37,95,2)]:
  a=Image.new('RGB',(1100,254),(18,30,23));d=ImageDraw.Draw(a)
  for j,m in enumerate(('movie-stock',sys.argv[2] if len(sys.argv)>2 else 'movie-new')):
   x=Image.open(H/m/case/f'{k:04d}.jpg')
   box=(118,0,851,273) if i==0 else (338,49,1071,322)
   src=x.crop(box).resize((550,205),Image.Resampling.LANCZOS)
   a.paste(src,(550*j,24));name=('ÖNCE','SONRA')[j]
   d.text((550*j+12,3),name,font=F,fill=(224,242,210))
   key=[14,26,53]
   if k in key:
    row=i*3+key.index(k);p=src.resize((450,168),Image.Resampling.LANCZOS)
    ss.paste(p.crop((0,11 if i==0 else 46,450,111 if i==0 else 146)),(450*j,row*120+20))
    sd.text((450*j+7,row*120+2),team+' · '+('FBX tokmak' if k==14 else 'Spor Ritmi' if k==26 else 'Gerçek tempo')+' · '+name,font=S,fill=(224,242,210))
  label=('FBX tokmak hazırlığı' if k<19 else 'Mevcut spor dalgası' if k<30 else 'Yalnız güçlenen dostlarda tempo' if k<82 else 'Tempo sona eriyor')
  d.text((13,231),team+' · M56 Mantar Davulcusu · '+label,font=F,fill=(226,240,217))
  a.save(D/f'{n:04d}.jpg',quality=92);n+=1
ss.save(H/'IMPACT.jpg',quality=79,optimize=True)
detail=Image.new('RGB',(800,540),(18,30,30));dd=ImageDraw.Draw(detail)
for i,(k,title) in enumerate(((15,'FBX tokmak'),(25,'Spor dalgası'),(49,'Güçlenen dostlar'))):
 for j,m in enumerate(('movie-stock',sys.argv[2] if len(sys.argv)>2 else 'movie-new')):
  p=Image.open(H/m/'740-0-ally-full'/f'{k:04d}.jpg').crop((165,33,650,221)).resize((400,155),Image.Resampling.LANCZOS)
  detail.paste(p,(j*400,i*180+24));dd.text((j*400+9,i*180+4),title+' / '+('ÖNCE' if j==0 else 'SONRA'),font=S,fill=(236,246,214))
detail.save(H/'DETAIL.jpg',quality=81,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(D/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(H/'Arena_M56_Spor_Ritmi.mp4')],check=True)
