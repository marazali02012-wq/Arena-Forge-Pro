from pathlib import Path
from PIL import Image,ImageDraw
import json
root=Path('.');paths=['red','green','green-flag','green-secret']
out={}
for z in paths:
 p=root/z/'proof-fixed'/'hands.json'
 k=json.loads(p.read_text());s={}
 for seat in ['host','peer']:
  v=[k[f][seat] for f in ['before','paid','after']]
  s[seat]={'hand':[len(q['hand']) for q in v],'draws':[q['draws'] for q in v],'due_queue':[len(q['due']) for q in v],'deck':[len(q['pile']) for q in v],'time':[round(q['elapsed'],3) for q in v]}
  assert s[seat]['hand']==([5,4,4] if seat=='peer' and z=='red' else [5,4,5]),(z,seat,s)
  assert not k['errors']
 out[z]={'sha':k['sha'],'seats':s}
(root/'EL-SONUC.json').write_text(json.dumps(out,indent=2)+'\n')
d0=Image.new('RGB',(1060,515),'#10191e');d=ImageDraw.Draw(d0)
for i,z in enumerate(paths[:2]):
 row=next(l[6:] for l in (root/z/'run.log').read_text().splitlines() if l.startswith('start '))
 order=json.loads(row)
 for j,seat in enumerate([1,2]):
  l='AB'[next(n for n,a in enumerate(order) if a['seat']==seat)]
  x=j*530;y=i*250
  a=Image.open(root/z/'proof-fixed'/f'{l}-HAND.png').convert('RGB');a.thumbnail((524,224))
  d.text((x+10,y+6),(('Once / ' if z=='red' else 'Sonra / ')+('Ev sahibi: 5 kart' if seat==1 else ('Ikinci oyuncu: 4 kart' if z=='red' else 'Ikinci oyuncu: 5 kart'))),fill='#ffe1a3')
  d0.paste(a,(x+(530-a.width)//2,y+23))
d0.save(root/'EL.webp',quality=80)
