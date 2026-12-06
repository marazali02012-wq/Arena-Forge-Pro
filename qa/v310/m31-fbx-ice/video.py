import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
H=Path(sys.argv[1]).resolve()
D=H/'film'; D.mkdir(exist_ok=True)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
pairs=['740-0-ally-full','740-0-ally-slow','800-1-enemy-full','800-1-enemy-slow']
ticks=[6,12,16,20,24,30]
sheet=Image.new('RGB',(1000,4*2*135),(12,24,40))
n=0
for idx,pair in enumerate(pairs):
 for k in range(4,48):
  canvas=Image.new('RGB',(1200,334),(13,25,39));d=ImageDraw.Draw(canvas)
  for j,mode in enumerate(['stock','new']):
   src=Image.open(H/f'movie-{mode}'/pair/f'{k:04d}.jpg')
   box=(236,12,748,231) if idx<2 else (392,98,904,317)
   img=src.crop(box).resize((600,256),Image.Resampling.LANCZOS)
   canvas.paste(img,(600*j,43))
   d.text((600*j+18,10),['ÖNCE','ADAY'][j],font=font,fill=(220,241,252))
   if k in ticks and k in (12,20):
    shape=src.crop(box).resize((500,214),Image.Resampling.LANCZOS)
    ys=(idx*2+(k==20))*135
    sheet.paste(shape.crop((0,22,500,157)),(500*j,ys))
  d.text((16,307),('Mavi' if idx<2 else 'Kırmızı')+' · '+('Kırılgan Buz: normal hedef' if idx%2==0 else 'Kırılgan Buz: önceden yavaşlatılmış hedef')+' · aynı savaş adımı',font=small,fill=(214,235,245))
  canvas.save(D/f'{n:04d}.jpg',quality=94)
  n+=1
sheet.resize((750,1620),Image.Resampling.LANCZOS).save(H/'VISUAL.jpg',quality=73,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(D/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(H/'Arena_M31_Kirilgan_Buz.mp4')],check=True)
