from pathlib import Path
import json,math,sys
a,b=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
assert len(a)==len(b)
steps=0;summary=[]
for x,y in zip(a,b):
 l=y['label'];k=l.rsplit('-',1)[-1]
 assert l==x['label'] and x['init']==y['init'] and len(x['trace'])==len(y['trace'])
 for p,q in zip(x['trace'],y['trace']):
  assert {i:j for i,j in p.items() if i not in ('fx','poses','draws')}=={i:j for i,j in q.items() if i not in ('fx','poses','draws')},(l,q['t'])
  assert [f[1:] for f in p['fx']]==[f[1:] for f in q['fx']],(l,q['t'],'events')
  steps+=1
 t=y['trace'][-1];assert not t['hits'] and not t['burn'],l
 events={v[0]:v for z in y['trace'] for v in z['fx']}
 roots=[v for v in events.values() if v[4]==411];cues=[v for v in events.values() if v[4]==3]
 first=next((z for z in y['trace'] if any(q[0]!=1 and q[4]>z['t'] for q in z['units'])),None)
 d=[v for z in y['trace'] for v in z['draws']];p=[v for z in y['trace'] for v in z['poses']]
 if k in ('absent','stun','normal'):
  assert not events and not d and not first,l
  if k=='normal':assert t['norm'] and len({round(q[1]) for q in p if q[0]=='strike'})>=5,l
 else:
  assert len(cues)==1,l
  expect={2,4,5,6}-{2} if k in ('immune','gate','barrier') else {2,4,5,6}
  if k=='move' and '-enemy-' in l:expect={2,3,4,5}
  assert first and len(roots)==len(expect),l
  units={u[0]:u for u in first['units']};actual={u[0] for u in first['units'] if u[4]>first['t']}
  assert actual==expect,(l,actual,expect)
  q=y['trace'][y['trace'].index(first)-1] if k=='move' else y['trace'][0]
  orig={q[0]:q for q in q['units']}
  for uid in actual:
   assert math.isclose(units[uid][4]-first['t'],.54 if k=='ward' and uid==2 else 1.2,abs_tol=1e-8),l
   assert units[uid][1:3]==orig[uid][1:3],l
  if k=='lite':assert not d and not p,l
  else:assert {i[1] for i in d if i[0]=='root'}==expect and len({round(i[1]) for i in p if i[0]=='root'})>=10,l
 summary.append(dict(case=l,steps=len(y['trace']),rootEvents=len(roots),woodFrames=sum(z[0]=='root' for z in d)))
print(json.dumps(dict(cases=len(summary),steps=steps,summary=summary),indent=2))

