import sys,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
paths=[Path(x) for x in sys.argv[1:3]]
data=[json.loads((p/'movement.json').read_text()) for p in paths]
assert len(data[0])==len(data[1])==2
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
im=Image.new('RGB',(930,604),'#10202a'); d=ImageDraw.Draw(im)
for ti,(a,b) in enumerate(zip(*data)):
 assert a['w']==b['w'] and a['team']==b['team'] and a['images']==b['images']
 assert len(a['trace'])==len(b['trace'])>=60
 for v,w in zip(a['trace'][:66],b['trace'][:66]):
  assert all(v[k]==w[k] for k in ('t','hp','enemyHp','x','enemyX','facing','hits')), (ti,v['t'])
  assert v['kind']=='af37_buz_elementali' and w['kind']=='af317_buz_body_candidate' and not w['err']
 for j,(source,path) in enumerate(zip((a,b),paths)):
  for i,kind in enumerate(('walk','attack','hurt')):
   p=source['trace'][source['images'][kind]]['vis'];x=round(p['x']); y=round(p['y'])
   image=Image.open(path/f"{source['w']}-{kind}.png")
   xx=10+i*307;yy=(ti*2+j)*150+21
   d.text((xx,yy-19),f"{'Dost' if ti==0 else 'Rakip'} / {'V316' if j==0 else 'Aday'}: "+['Yürüme','Vuruş','Darbe alma'][i],font=f,fill='white')
   im.paste(image.crop((x-72,y-88,x+84,y+8)).resize((303,126)),(xx,yy))
 print(a['team'],len(a['trace'][:66]),a['trace'][65]['hits'],a['trace'][65]['hp'],a['trace'][65]['enemyHp'])
im.save(sys.argv[3],quality=89)
