import json,collections
from pathlib import Path
from PIL import Image,ImageDraw
out=[]
for name,path,lane in [('Üst','upper/proof-fixed',0),('Orta','proof-fixed',1),('Alt','lower/proof-fixed',2)]:
 p=Path(path); j=json.loads((p/'WALK.json').read_text()); cards=json.loads((p/'CARD.json').read_text())
 assert j['lane']==lane and j['uses']==[1,1] and not j['errors']
 assert all(t['cost']=='2' and t['energy']=='2 / 2' and 'energy-ready' in t['className'] for t in cards)
 h=next(t for t in j['trace'] if t['seat']==1); a=next(t for t in j['trace'] if t['seat']==2)
 hit=[m for m in h['hits'] if m['amount']>0 and m['lane']==lane]
 hostNumbers=collections.Counter((n['t'],n['s']) for n in h['enqueues'])
 actual=collections.Counter((m['t'],'-'+str(m['amount'])) for m in hit)
 assert not actual-hostNumbers, (name,actual-hostNumbers)
 assert len({v['source'] for v in hit})==4
 screens=[]
 for s in j['trace']:
  f=next(x for x in s['frames'] if len(x['rows'])==4 and all(isinstance(u.get('id'),int) for u in x['rows']) and len({u['id'] for u in x['rows']})==4)
  counts={team:sum(u['team']==team and u['lane']==lane for u in f['rows']) for team in ('ally','enemy')}
  assert list(counts.values())==[2,2]
  numbers=[n for n in s['enqueues'] if s['width']*.1<n['x']<s['width']*.9]
  screens.append(dict(width=s['width'],seat=s['seat'],counts=counts,numbers=len(numbers)))
 out.append(dict(lane=name,meleeHPEvents=len(hit),matchingNumbersDuringHit=len(hit),attackers=len({v['source'] for v in hit}),remoteDisplayIDs=len({x['seen'] for x in a['enqueues'] if x['seen']>0}),screens=screens))
Path('SONUC.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(out)
images=[]
for path,labels in [('upper/proof-fixed',('A','B')),('proof-fixed',('A','B')),('lower/proof-fixed',('A','B'))]:
 pair=[]
 for l in labels:
  source=Path(path)/f'{l}-2.png'
  im=Image.open(source).convert('RGB').crop((0,0,740 if l=='A' else 800,229))
  im.thumbnail((400,120))
  pair.append(im)
 images.append(pair)
o=Image.new('RGB',(800,350),'#191919')
for i,pair in enumerate(images):
 for j,im in enumerate(pair):o.paste(im,(j*400+(400-im.width)//2,i*116))
o.save('KILICLI-ASKER.webp',quality=82)
