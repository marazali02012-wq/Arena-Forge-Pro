from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import json, sys
p=Path(sys.argv[1]); rows=json.loads((p/'casts.json').read_text())
font=ImageFont.truetype('DejaVuSans.ttf',17)
names=[r for r in rows if r['team']=='ally']
for b in range(0,len(names),5):
    subset=names[b:b+5]
    board=Image.new('RGB',(1110,207*len(subset)+30),'#151b24')
    d=ImageDraw.Draw(board)
    for i,h in enumerate(('Hazırlık / yol','İlk temas','+0,8 sn')):
        d.text((i*370+12,5),h,font=font,fill='#e5e7f3')
    for i,r in enumerate(subset):
        y=30+i*207
        d.text((12,y),r['pre']['name']+' / '+r['id'],font=font,fill='#e5e7f3')
        for j,s in enumerate(('travel','contact','after')):
            im=Image.open(p/f"{r['id']}-ally-{s}.jpg").convert('RGB')
            board.paste(ImageOps.contain(im,(368,180)),(j*370+1,y+23))
    board.save(p/f'board-{b//5+1}.jpg',quality=91)
