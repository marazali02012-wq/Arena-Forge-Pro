from pathlib import Path
import json,math
old,final,bad=[json.loads(Path(d,'results.json').read_text()) for d in ('old','polished','fallback-polished')]
assert len(old)==len(final)==8 and len(bad)==1 and bad[0]==old[0]
s=[]
for a,b in zip(old,final,strict=True):
 assert {k:v for k,v in a.items() if k!='trace'}=={k:v for k,v in b.items() if k!='trace'}
 x,y=a['trace'],b['trace']
 mech=lambda r:{k:v for k,v in r.items() if k not in ('flight','impact')}
 assert list(map(mech,x))==list(map(mech,y)) and all(not q['errors'] for q in y) and len(y)==61
 former=[r for r in x if r['impact']];new=[r for r in y if r['flight']]; hits=[h['before']-h['after'] for h in y[-1]['hits']]
 mode=a['mode']; d={}
 assert not any(r['impact'] for r in y)
 if mode in ('normal','shield','kill'):
  assert former and new
  event=next(q for q in new[0]['events'] if q[0]=='lib')
  assert math.isclose(new[0]['t'],event[2],abs_tol=1e-7) and event[3]==.72
  assert math.isclose(event[4],new[0]['actor'][1],abs_tol=1e-7)
  assert new[0]['hits'] and all(math.isclose(z['t'],event[2],abs_tol=1e-7) for z in new[0]['hits'])
  assert new[-1]['t']-new[0]['t']<=.49 and all(0<=p[5]<=11 and p[3]<=38 for r in new for p in r['flight'])
  sign=1 if a['team']=='ally' else -1
  assert all(p[4]==sign for r in new for p in r['flight'])
  assert len({(p[0],p[1]) for r in new for p in r['flight']})==1
  if mode=='normal':assert hits==[34,34,34,34]
  if mode=='shield':assert hits==[0,34,34,34]
  if mode=='kill':assert hits[0]==1 and any(r['grave'] for r in y)
  d.update(t0=event[2],eventLife=event[3],lastVisible=round(new[-1]['t']-new[0]['t'],2),maxHeight=max(q[3] for r in new for q in r['flight']))
 else:
  assert not new and not former
  if mode=='cancel':assert not hits
  if mode=='other':assert hits
 s.append(dict(case=[a[k] for k in ('team','w','lane','mode')],steps=61,oldFrames=len(former),newFrames=len(new),hits=hits,sameMechanics=True,**d))
print(json.dumps(dict(cases=s,fallbackExact=True),indent=2))
