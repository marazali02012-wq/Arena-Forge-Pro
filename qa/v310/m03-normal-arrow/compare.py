import json
from pathlib import Path
load=lambda f:json.loads(Path(f,'results.json').read_text())
old,new,bad=map(load,['before','after','fallback'])
assert len(old)==len(new)==8 and len(bad)==1 and old[0]==bad[0]
summary=[]
for x,y in zip(old,new,strict=True):
 a,b=x['trace'],y['trace'];same=lambda r:{k:v for k,v in r.items() if k not in ('stock','ash')}
 assert {k:v for k,v in x.items() if k!='trace'}=={k:v for k,v in y.items() if k!='trace'}
 assert len(a)==len(b)==80 and list(map(same,a))==list(map(same,b))
 assert all(not z['errors'] for z in b)
 original=[r for r in a if r['stock']]
 ash=[r for r in b if r['ash']]
 m=x['mode']
 h=b[-1]['normal'];hits=[round(r[2]-r[3],4) for r in h]
 if m in ('normal','kill','shield'):
  assert original and ash and not any(r['stock'] for r in b)
  assert ash[0]['t']==original[0]['t'] and len(ash)==len(original)
  assert all(v[4]==(1 if y['team']=='ally' else -1) and v[2]<=33 for r in ash for v in r['ash'])
  assert all(r['shots'] for r in ash)
  if m=='kill':assert hits[0]==1 and any(r['graves'] for r in b)
  if m=='shield':assert hits and not any(hits)
  if m=='normal':assert hits and hits[0]>0
 else:
  assert not ash and [r['stock'] for r in a]==[r['stock'] for r in b]
  if m=='skill':assert any(t['flight'] for t in b) and any(t['impact'] for t in b)
  if m=='other':assert original and hits
 summary.append(dict(scenario=[x[k] for k in ('team','w','lane','mode')],ticks=80,
   existing=len(original),new=len(ash),damage=hits,unchanged=True,ordinaryProjectileCount=len(b[-1]['resolved'])))
entry=load('entry-final')
assert len(entry)==2 and {r['team'] for r in entry}=={'ally','enemy'}
for q in entry:
 assert q['init']['count']==2 and all(not t['errors'] for t in q['trace'])
 assert any(v['key']=='summon_circle'+('_red' if q['team']=='enemy' else '') for t in q['trace'] for v in t['visuals'])
print(json.dumps(dict(shotCases=summary,corruptFallbackExact=True,retainedEntrance=[e['team'] for e in entry]),indent=2))
