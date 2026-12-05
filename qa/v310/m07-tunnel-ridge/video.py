"""Before/after from matching real Chromium captures. No re-rendered gameplay."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import subprocess,sys
a,b,o=map(Path,sys.argv[1:4]);w,h=656,624
cases=[('plain','Açık taş zemin'),('night','Karanlık zemin')]
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title=ImageFont.truetype(font,26);label=ImageFont.truetype(font,20);foot=ImageFont.truetype(font,16)
def heading(i,terrain):
 d=ImageDraw.Draw(i);d.text((24,14),f'Toprak Yarıcı  /  {terrain}',font=title,fill='#f5eadb')
 d.text((24,57),'ÖNCE',font=label,fill='#c4cbd1');d.text((24,319),'SONRA · 3D kayadan üretilen iz',font=label,fill='#ebc78e')
 d.text((24,588),'Gerçek oyun kareleri · Karşılaştırma için yavaş oynatma',font=foot,fill='#c4cbd1')
def canvas(aimg,bimg,terrain,box=(253,62,621,209)):
 i=Image.new('RGB',(w,h),'#1c2129');heading(i,terrain)
 for fn,y in [(aimg,85),(bimg,347)]:
  src=Image.open(fn).convert('RGB').crop(box)
  src=ImageOps.contain(src,(608,226),Image.Resampling.LANCZOS)
  i.paste(src,((w-src.width)//2,y+(226-src.height)//2))
 return i
with subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','15','-i','-','-c:v','libx264','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart',str(o)],stdin=subprocess.PIPE) as p:
 for kind,t in cases:
  m=list(sorted((a/'motion'/kind).glob('*.jpg')))
  n=list(sorted((b/'motion'/kind).glob('*.jpg')))
  assert len(m)==len(n) and len(m)>=40
  for j,(x,y) in enumerate(zip(m,n)):
   im=canvas(x,y,t)
   for _ in range(7 if j==0 else 1):p.stdin.write(im.tobytes())
 p.stdin.close()
 assert p.wait()==0
canvas(a/'plain-740-ally-1-travel.png',b/'plain-740-ally-1-travel.png',cases[0][1]).resize((492,468)).save(Path(__file__).with_name('proof.webp'),quality=79)
