"""Stock and candidate actual battle frames from identical engine setup (cropped HUD)."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import subprocess,sys
a,b,o=map(Path,sys.argv[1:4]);w,h=656,624
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title=ImageFont.truetype(font,25);label=ImageFont.truetype(font,20);foot=ImageFont.truetype(font,16)
def canvas(aimg,bimg,team,box):
 i=Image.new('RGB',(w,h),'#1c2129');d=ImageDraw.Draw(i)
 d.text((24,14),f'Gölge Suikastçı  /  {team}',font=title,fill='#f1e8fa')
 d.text((24,57),'ÖNCE',font=label,fill='#c4cbd1');d.text((24,319),'SONRA · özgün 3D gölge izi',font=label,fill='#c6a1f8')
 d.text((24,588),'Gerçek oyun kareleri · Karşılaştırma için yavaş oynatma',font=foot,fill='#c4cbd1')
 for f,y in [(aimg,85),(bimg,347)]:
  j=ImageOps.contain(Image.open(f).convert('RGB').crop(box),(608,226),Image.Resampling.LANCZOS)
  i.paste(j,((w-j.width)//2,y+(226-j.height)//2))
 return i
with subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','15','-i','-','-c:v','libx264','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart',str(o)],stdin=subprocess.PIPE) as p:
 for side,title_,box in [('ally','Mavi takım',(275,58,607,209)),('enemy','Kırmızı takım',(133,58,465,209))]:
  m=list(sorted((a/'motion'/side).glob('*.jpg')));n=list(sorted((b/'motion'/side).glob('*.jpg')))
  assert len(m)==len(n)==50
  for i,(x,y) in enumerate(zip(m,n)):
   if i>34:break
   j=canvas(x,y,title_,box)
   for _ in range(5 if i in (0,34) else 1):p.stdin.write(j.tobytes())
 p.stdin.close();assert p.wait()==0
shot='enemy-2-800-soft-night-hit.png';canvas(a/shot,b/shot,'Karanlık zemin',(142,103,474,227)).resize((492,468)).save(Path(__file__).with_name('proof.webp'),quality=80)
