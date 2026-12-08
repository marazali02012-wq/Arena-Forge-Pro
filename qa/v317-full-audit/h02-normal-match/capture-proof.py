from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json

p=Path('proof-fixed')
d=json.loads((p/'result.json').read_text())
out=Image.new('RGB',(899,455),'#181b26')
draw=ImageDraw.Draw(out)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
for i,label in enumerate(('A','B')):
    for j,(stage,tag) in enumerate((('LIVE','MAÇ'),('NORMAL-RESULT','SONUÇ'))):
        x=5+j*448;y=5+i*225
        code=d['result'][i]['consensus']
        draw.text((x+4,y+2),f'{label} · {tag}'+(f" · { {'win':'ZAFER','loss':'MAĞLUBİYET','draw':'BERABERLİK'}.get(code,'DOĞRULANMADI')}" if j else ""),font=f,fill='#ffda91')
        im=Image.open(p/f'{label}-{stage}.png').convert('RGB')
        im.thumbnail((440,197))
        out.paste(im,(x+(440-im.width)//2,y+24))
out.save('MAC-KANIT.webp',quality=76,method=6)
