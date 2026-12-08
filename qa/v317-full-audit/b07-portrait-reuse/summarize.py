#!/usr/bin/env python3
from collections import Counter
import json,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
def take(which):
 p=Path(which)
 ir=json.loads((p/'image-audit-raw.json').read_text())
 game=json.loads((p/'result.json').read_text())
 matched=[a for a in ir['src'] if a['phase']=='menu' and a['round']!='boot' and '/:13577:' in a['stack']]
 return {'sha256':game['sha256'],'width':game['width'],'rounds':dict(Counter(a['round'] for a in matched)),'assignments':len(matched),'distinct_images':len({a['img'] for a in matched}),'page_errors':game['page_errors']}
before,after=take('before'),take('after')
assert before['assignments']==236 and after['assignments']==0,(before,after)
assert not before['page_errors'] and not after['page_errors']
fig=Image.new('RGB',(800,450),'#14232b');d=ImageDraw.Draw(fig)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
roster={}
for j,(w,suffix) in enumerate(((740,''),(800,'-800'))):
 a,b=[json.loads(Path(f'visual-{x}{suffix}/roster.json').read_text()) for x in ('before','after')]
 assert a==b and a['count']==66 and a['portraits']==59 and a['screen']=='minions',(a,b)
 roster[w]=a
 for i,x in enumerate(('before','after')):
  im=Image.open(f'visual-{x}{suffix}/roster.png');im.thumbnail((395,198))
  fig.paste(im,(i*400,j*225+23));d.text((i*400+4,j*225+4),('Önce' if i==0 else 'Aday')+f' · {w}×360',font=font,fill='white')
fig.save('PORTRE-KONTROL.webp',quality=79)
print(json.dumps({'before':before,'after':after,'visual_roster':roster},indent=2))
