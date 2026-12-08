from pathlib import Path
from PIL import Image,ImageDraw
import json
d=Path(__file__).resolve().parent.parent
states={}
for key in ('before','after'):
 base=d/f'h03-hud-pair-{key}'/'proof-fixed'
 states[key]=json.loads((base/'HUD.json').read_text())
y,x=states['before'],states['after']
assert [r['stage'] for r in y]==[r['stage'] for r in x]==['cross','after','late']
assert len({a['arena'] for s in states.values() for r in s for a in r['client']})==1
for a,b in zip(y,x):
 for i,(orig,fixed) in enumerate(zip(a['client'],b['client'])):
  assert orig['timer']['rect']==fixed['timer']['rect']
  assert orig['mode']['name']==fixed['mode']['name']
  assert orig['mode']['rect']==fixed['mode']['rect']
  assert orig['event']['display']==fixed['event']['display']
  assert orig['mode']['display']==fixed['mode']['display']
  if i==0:
   assert orig['mode']['opacity']==1
   assert fixed['mode']['opacity']==(0 if a['stage']=='cross' else 1)
  else: assert fixed['mode']['opacity']==orig['mode']['opacity']
o=Image.new('RGB',(746,404),'#17212b'); draw=ImageDraw.Draw(o)
for i,(key,title) in enumerate((('before','ONCE'),('after','SONRA'))):
 box=d/f'h03-hud-pair-{key}'/'proof-fixed'
 for j,(fn,label) in enumerate((('A-OVERLAP.png','DEV GECERKEN'),('A-LATE.png','DEV UZAKLASINCA'))):
  im=Image.open(box/fn).convert('RGB')
  im=im.resize((360,175),Image.Resampling.LANCZOS)
  xp=9+i*372;yp=j*202
  draw.text((xp,yp+5),title+' · '+label,fill='#ffda94')
  o.paste(im,(xp,yp+20))
o.save('HUD-KANIT.webp',quality=76)
Path('SONUC.json').write_text(json.dumps(states,indent=2,ensure_ascii=False)+'\n')
print('PASS: same arena, unchanged timer and caption geometry, opacity 1→0→1 at 740 px, 800 px unchanged')
