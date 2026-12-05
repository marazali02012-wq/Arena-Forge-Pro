import json,math
from pathlib import Path
old,new,bad=[json.loads(Path(d,'results.json').read_text()) for d in ['old','new','bad']]
assert len(old)==len(new)==8 and len(bad)==1 and bad[0]==old[0]
cases=[]
for x,y in zip(old,new,strict=True):
 assert {k:v for k,v in x.items() if k!='trace'}=={k:v for k,v in y.items() if k!='trace'}
 a,b=x['trace'],y['trace']; assert len(a)==len(b)==100
 def mechanics(t):return {k:v for k,v in t.items() if k!='flight'}
 assert list(map(mechanics,a))==list(map(mechanics,b))
 assert all(not q['flight'] for q in a) and all(not q['errors'] for q in b)
 frames=[r for r in b if r['flight']]
 hit=b[-1]['hits'][0] if b[-1]['hits'] else None
 artifacts=dict(case=[x[k] for k in ['team','w','lane','mode']],steps=100,visibleFlight=len(frames),originalImpactFrames=sum(bool(z['impact']) for z in b),sameMechanics=True)
 if x['mode'] in ('cancel','other'):
  assert not frames
  if x['mode']=='cancel':assert hit is None
  if x['mode']=='other':assert any(any(v[0]=='scout_arrow' for v in q['events']) for q in b)
 else:
  assert len(frames)==9 and hit
  begin=next(z for z in frames[0]['events'] if z[0]=='scout_arrow')
  sign=1 if x['team']=='ally' else -1
  assert math.isclose(frames[0]['t'],begin[2],abs_tol=1e-6) and frames[-1]['t']<=hit['t']
  pos=[r['flight'][0] for r in frames]
  assert all(sign*(p1[0]-p0[0])>1 for p0,p1 in zip(pos,pos[1:]))
  assert all(v[4]==sign and 25<=v[2]<=46 for v in pos)
  h=next(r for r in b if r['hits']); dmg=hit['before']-hit['after']
  if x['mode']=='normal':
   assert dmg==12 and math.isclose(h['target'][3]-hit['t'],1.7) and math.isclose(h['target'][5]-hit['t'],2.8)
  elif x['mode']=='shield':assert dmg==0 and not h['target'][3]
  elif x['mode']=='kill':assert hit['after']==0 and any(q['graves'] for q in b)
  artifacts.update(damage=dmg,baselineContactPreserved=True,
                   releaseToHit=round(hit['t']-begin[2],3))
 cases.append(artifacts)
print(json.dumps(dict(cases=cases,fallbackExact=True),indent=2))
