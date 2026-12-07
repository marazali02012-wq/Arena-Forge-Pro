import json,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
B,A=map(Path,sys.argv[1:])
a,b=(json.loads((o/'result.json').read_text()) for o in (B,A))
assert len(a)==len(b)==4
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
out=Image.new('RGB',(760,426),'#101520')
d=ImageDraw.Draw(out)
d.text((36,6),'Önce: yalnız kalkan halkası',font=font,fill='white')
d.text((398,6),'Sonra: çizilmiş kemik plakalar',font=font,fill='white')
for k,(o,n) in enumerate(zip(a,b)):
 assert (o['team'],o['lane'],o['width'])==(n['team'],n['lane'],n['width'])
 for p,q in zip(o['trace'],n['trace']):
  assert p['state']==q['state'],(k,p['state'],q['state'])
 assert any(t['fx'] and t['fx']['ready'] and .18<t['fx']['p']<.46 for t in n['trace'])
 i=next(i for i,t in enumerate(n['trace']) if t['fx'] and .30<t['fx']['p']<.45)
 t=n['trace'][i]['fx'];x,y=round(t['x']),round(t['y'])
 for j,s in enumerate([B,A]):
  im=Image.open(s/f'{k}-{i}.png').crop((x-76,y-50,x+76,y+11))
  out.paste(im.resize((304,98)),(35+j*362,26+k*99))
 print(k,o['team'],o['lane'],n['trace'][i]['state']['shield'],n['trace'][i]['state']['fx'])
out.save('KEMIK-DUVARI-KANIT.webp',quality=90)
