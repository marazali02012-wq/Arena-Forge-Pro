import json
from pathlib import Path
from PIL import Image,ImageDraw
res={'normal':[],'targetLost':[]}
out=Image.new('RGB',(810,488),'#131d28');draw=ImageDraw.Draw(out)
for row,s in enumerate(('740-ally','800-enemy','vanish-800')):
 p=Path(s);z=json.loads((p/'clip.json').read_text());i=z['first'];r=z['trace'];j=next(n for n,row in enumerate(r) if row['flights'])
 for col,(n,k) in enumerate(((j,'OK CIKISI'),(j+2,'UCUS'),(i,'SONUC'))):
  im=Image.open(p/f'{n:03}.jpg').convert('RGB');w,h=im.size
  im=im.crop((w*.23,70,w*.79,227)).resize((258,123))
  x=col*270;y=row*163;draw.text((x+5,y+5),f'{s.upper()} · {k}',fill='#ffdb8e');out.paste(im,(x+5,y+23))
for w in (740,800):
 for side in ('ally','enemy'):
  p=Path(f'{w}-{side}');z=json.loads((p/'clip.json').read_text());i=z['first'];r=z['trace']
  j=next(n for n,row in enumerate(r) if row['flights']);p0=r[j]['flights'][0];hit=r[i]['resolved'][0]
  assert p0['kind']==hit['kind']=='arrow' and hit['hit'] and hit['t0']==p0['t0']
  assert r[j]['tau']==0 and r[j-1]['tau']<0 and r[i]['tau']>0
  assert r[i]['enemyHp']==r[i-1]['enemyHp']-72 and all(f['enemyHp']==10000 for f in r[j:i])
  assert all(len(f['flights'])==1 for f in r[j:i]) and len(r[i]['resolved'])==1
  assert abs(hit['done']-r[i]['t'])<1e-6 and hit['done']>=hit['t1'] and not r[i]['flights']
  assert r[i]['counter']==(23 if side=='enemy' else 0)
  res['normal'].append({'width':w,'side':side,'launch':round(p0['t0'],3),'resolution':round(hit['done'],3),'flightMs':round((hit['done']-p0['t0'])*1000),'damage':72,'incomingDamageAfterLaunch':r[i]['counter']})
 p=Path(f'vanish-{w}');z=json.loads((p/'clip.json').read_text());i=z['first'];r=z['trace'];hit=r[i]['resolved'][0]
 assert not hit['hit'] and r[i]['enemyHp']==r[i-1]['enemyHp']==0 and r[i]['graves']==1 and not r[i]['aliveTarget']
 res['targetLost'].append({'width':w,'extraDamage':0,'graveCount':1})
Path('SONUC.json').write_text(json.dumps(res,indent=2)+'\n')
out.save('OK.webp',quality=78)
print(res)
