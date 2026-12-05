from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys
old,new,output=map(Path,sys.argv[1:])
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
def frame(p,team,i):
 return Image.open(p/'motion'/team/f'{i:04d}.jpg')
b=Image.new('RGB',(480,836),(14,15,26));d=ImageDraw.Draw(b)
d.text((12,8),'M08  •  ESKİ',font=f,fill=(216,218,231))
d.text((252,8),'M08  •  YENİ',font=f,fill=(214,205,255))
for j,(team,i,title) in enumerate([('ally',25,'Açık saha  •  temas'),('ally',27,'Açık saha  •  iz dağılır'),
                                 ('enemy',25,'Koyu saha  •  ters yön'),('enemy',27,'Koyu saha  •  iz dağılır')]):
 y=28+j*202
 d.text((12,y),title,font=f,fill=(216,218,231))
 for k,p in enumerate([old,new]):b.paste(frame(p,team,i),(240*k,y+24))
b.save(output,'WEBP',quality=84)
