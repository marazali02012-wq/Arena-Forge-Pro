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
 key={11:'FBX açılış',25:'Gerçek saptırma',37:'Beklemede isabet',97:'Süre sonrasında isabet'}
 for k in [*range(2,38),*range(39,118,2)]:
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
  msg=('FBX pervaneyi açıyor' if k<19 else 'Açık savunma' if k<23 else 'İlk gerçek saptırma' if k<32 else 'Beklerken gelen mermi isabet ediyor' if k<50 else 'İkinci uygun mermi' if k<85 else 'Savunma sona eriyor; sonraki mermi isabet')
  dd.text((12,231),f'{team} · M57 Sedef Pervane · {msg}',font=big,fill='#e7f5dc')
  pic.save(out/f'{frame:04d}.jpg',quality=91);frame+=1
board.save(root/'IMPACT.jpg',quality=80,optimize=True)
detail=Image.new('RGB',(800,540),'#14231c');d=ImageDraw.Draw(detail)
for i,(k,name) in enumerate(((12,'FBX pervane'),(26,'Saptırılan ok'),(37,'İsabet eden ok'))):
 for j,mode in enumerate(('movie-stock',new)):
  im=Image.open(root/mode/'740-0-ally-full'/f'{k:04d}.jpg').crop((290,33,717,200)).resize((400,155),Image.Resampling.LANCZOS)
  detail.paste(im,(400*j,180*i+23));d.text((400*j+8,180*i+3),name+' · '+('ÖNCE','SONRA')[j],font=small,fill='#e9f4e0')
detail.save(root/'DETAIL.jpg',quality=82,optimize=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','20','-i',str(out/'%04d.jpg'),'-c:v','libx264','-crf','20','-vf','format=yuv420p','-movflags','faststart',str(root/'Arena_M57_Sedef_Saptirmasi.mp4')],check=True)
