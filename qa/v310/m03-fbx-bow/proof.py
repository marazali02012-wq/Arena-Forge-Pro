from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys
old,new,out=map(Path,sys.argv[1:])
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
res=Image.new('RGB',(640,828),'#101623');d=ImageDraw.Draw(res)
d.text((12,8),'Önce • Mevcut duruş',font=f,fill='white')
d.text((334,8),'Sonra • KayKit FBX',font=f,fill='#bce9ec')
for i,(kind,team,frame,title) in enumerate([
 ('normal','ally',20,'Normal ok: yayı germe'),
 ('normal','ally',22,'Normal ok: bırakma'),
 ('skill','enemy',8,'Donduran Ok: yayı germe'),
 ('skill','enemy',10,'Donduran Ok: yaydan çıkış'),
]):
 y=33+198*i
 d.text((12,y),title,font=f,fill='#d0e9f0')
 for j,x in enumerate([old,new]):
  im=Image.open(x/'motion'/kind/team/f'{frame:04d}.png').convert('RGB')
  ay=139 if team=='enemy' else 46
  im=im.crop((ay,17,ay+220,133)).resize((320,169),Image.Resampling.LANCZOS)
  res.paste(im,(j*320,y+21))
res.save(out,'WEBP',quality=85)
