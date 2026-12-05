from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
wd=Path(sys.argv[1]);out=Path(sys.argv[2])
b=Image.new('RGB',(1040,660),'#0f1925')
d=ImageDraw.Draw(b)
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
d.text((18,12),'ARENA FORGE PRO  /  M1 · YAN YANA',font=font(24),fill='#edf7ff')
d.text((18,48),'Sol: önceki test sürümü   •   Sağ: FBX uyumlu 3D efekti',font=font(16),fill='#a8d9eb')
for j,(side,i,label) in enumerate((('ally',1,'Mavi takım · öncü kılıç'),('ally',2,'Mavi takım · ikinci kılıç'),('enemy',2,'Kırmızı takım · ters yön'))):
    y=84+j*191
    d.text((18,y),label,font=font(16),fill='#d7effa')
    for v,x in (('base',18),('candidate',526)):
        im=Image.open(wd/f'{v}-740-{side}-1-skill-{i}.png').convert('RGB').crop((244,69,498,148)).resize((498,155),Image.Resampling.LANCZOS)
        b.paste(im,(x,y+25))
b.save(out,quality=92,optimize=True)
