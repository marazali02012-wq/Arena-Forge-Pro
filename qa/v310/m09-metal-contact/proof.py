from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,sys
a,b,out=map(Path,sys.argv[1:])
title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
def stamps(team):
 c=next(r for r in json.loads((b/'results.json').read_text()) if r['mode']=='basic' and r['team']==team)
 return [i for i,r in enumerate(c['trace']) if any(v['type']=='metal' for v in r['paints'])]
view=Image.new('RGB',(460,828),'#161522');dr=ImageDraw.Draw(view)
for x,label in [(10,'ESKİ • Ortak parlama'),(240,'YENİ • Metal temas')]:
 dr.text((x,7),label,font=title,fill='#fbf3e6')
for n,(team,j) in enumerate([('ally',1),('ally',3),('enemy',1),('enemy',3)]):
 y=28+n*200; t=stamps(team)[j]
 dr.text((10,y),('Açık saha' if team=='ally' else 'Koyu saha')+'  /  '+('Temas' if j==1 else 'Dağılma'),font=title,fill='#eee3be')
 for x,o in [(0,a),(230,b)]:view.paste(Image.open(o/'motion'/team/f'{t:04}.jpg'),(x,y+23))
view.save(out,'WEBP',quality=85)
