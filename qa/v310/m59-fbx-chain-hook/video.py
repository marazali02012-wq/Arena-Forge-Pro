import sys,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
root=Path(sys.argv[1]).resolve();out=root/'film';out.mkdir(exist_ok=True)
new=sys.argv[2] if len(sys.argv)>2 else 'movie-new'
big=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
board=Image.new('RGB',(900,840),'#14231c');bd=ImageDraw.Draw(board);frame=0
for i,case in enumerate(('740-0-ally-full','800-1-enemy-full')):
 team=('Mavi','Kırmızı')[i]
 key={14:'FBX ile kanca uçuşu',22:'Gerçek zincir çekişi',28:'Yakın isabet',75:'Zincir kapandı'}
 for k in [*range(8,44),*range(45,90,2)]:
  pic=Image.new('RGB',(1100,254),'#14231c');dd=ImageDraw.Draw(pic)
  for j,mode in enumerate(('movie-stock',new)):
   im=Image.open(root/mode/case/f'{k:04d}.jpg')
   crop=(170,0,903,273) if i==0 else (325,54,1058,327)
   tile=im.crop(crop).resize((550,205),Image.Resampling.LANCZOS)
   pic.paste(tile,(550*j,24));lab=('ÖNCE','SONRA')[j]
   dd.text((550*j+12,2),lab,font=big,fill='#e5f3d7')
   if k in key:
    rr=i*4+list(key).index(k);part=tile.resize((450,168),Image.Resampling.LANCZOS)
    top=16 if i==0 else 52
    board.paste(part.crop((0,top,450,top+86)),(450*j,105*rr+19))
    bd.text((450*j+7,105*rr+2),f'{team} · {key[k]} · {lab}',font=small,fill='#e7f5dc')
  msg=('FBX yönüyle kanca uçuşu' if k<18 else 'Yalnız gerçek zincir çekişi' if k<27 else 'Yakın isabet' if k<32 else 'Zincir kapandı')
  dd.text((12,231),f'{team} · M59 Zincir Kıran · {msg}',font=big,fill='#e7f5dc')
  pic.save(out/f'{frame:04d}.jpg',quality=91);frame+=1
board.save(root/'IMPACT.jpg',quality=80,optimize=True)
detail=Image.new('RGB',(800,540),'#14231c');d=ImageDraw.Draw(detail)
for i,(k,name) in enumerate(((14,'FBX kanca uçuşu'),(22,'Gerçek çekiş'),(28,'Yakın isabet'))):
 for j,mode in enumerate(('movie-stock',new)):
  im=Image.open(root/mode/'740-0-ally-full'/f'{k:04d}.jpg').crop((245,30,780,239)).resize((400,155),Image.Resampling.LANCZOS)
  detail.paste(im,(400*j,180*i+23));d.text((400*j+8,180*i+3),name+' · '+('ÖNCE','SONRA')[j],font=small,fill='#e9f4e0')
detail.save(root/'DETAIL.jpg',quality=82,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(out/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(root/'Arena_M59_Zincir_Kancasi.mp4')],check=True)
