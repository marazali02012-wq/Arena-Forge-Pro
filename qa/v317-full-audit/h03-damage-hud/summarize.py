from collections import Counter
from itertools import combinations
from pathlib import Path
import re,json
def read(p):
 data=json.loads(Path(p,'proof-fixed/WALK.json').read_text())
 assert data['uses']==[1,1] and not data['errors']
 out=[]
 for q in data['trace']:
  w=q['width']
  num=[[v for v in f['words'] if re.fullmatch(r'-\d+',v[0]) and w*.1<v[1]<w*.9] for f in q['words']]
  vals=[v for f in num for v in f]
  near=sum(any(abs(a[1]-b[1])<9 and abs(a[2]-b[2])<8 for a,b in combinations(f,2)) for f in num)
  counts=Counter((x['t'],x['s']) for x in q['enqueues'])
  hits=Counter((x['t'],'-'+str(x['amount'])) for x in q['hits'] if x['amount']>0)
  assert not hits-counts
  if q['seat']==1:assert len({x['source'] for x in q['hits'] if x['amount']>0})==4
  assert len(vals)>0 and len({v[0] for v in vals})>2
  out.append(dict(width=w,seat=q['seat'],sameTickDamage=sum(hits.values()),damageVisibleFrames=sum(bool(f) for f in num),hudBandDraws=sum(v[2]<62 for v in vals),yMin=min(v[2] for v in vals),nearNumberFrames=near))
 return out
rows={key:read(key) for key in ('before','after','spread')}
assert all(x['hudBandDraws']>0 for x in rows['before'])
assert all(x['hudBandDraws']==0 for x in rows['after'])
assert all(x['hudBandDraws']==x['nearNumberFrames']==0 for x in rows['spread'])
if Path('spread-mid/proof-fixed/WALK.json').exists():
 rows['middleRegression']=read('spread-mid')
Path('SONUC.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print(rows)
