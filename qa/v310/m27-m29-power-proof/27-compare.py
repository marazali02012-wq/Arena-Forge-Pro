from pathlib import Path
import math,json,sys
a,b=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
assert len(a)==len(b)
n=0;kinds={};summary={}
for x,y in zip(a,b):
 label=y['label'];k=label.rsplit('-',1)[-1]
 assert label==x['label'] and x['init']==y['init'] and len(x['trace'])==len(y['trace'])
 for v,w in zip(x['trace'],y['trace']):
  assert {i:j for i,j in v.items() if i not in ('poses','draws')}=={i:j for i,j in w.items() if i not in ('poses','draws')},(label,w['t'])
  n+=1
 t=y['trace'][-1];h=t['hits'];event={}
 for z in y['trace']:
  for v in z['fx']:event[v[0]]=v
 poses=[u for s in y['trace'] for u in s['poses']];draws=[u for s in y['trace'] for u in s['draws']]
 shield=next((s for s in y['trace'] if any(u[0]==1 and u[3]>0 for u in s['units'])),None)
 if k in ('normal','absent','stun'):
  assert not event and not h and not draws and not shield,label
  if k=='stun':assert all(z[0]=='guard' for z in poses),label
  else:assert not poses,label
  if k=='normal':assert t['norm'],label
 else:
  u=next(u for u in shield['units'] if u[0]==1)
  assert u[3]==math.ceil(u[2]*.24) and math.isclose(u[4]-shield['t'],3.5,abs_tol=1e-8),label
  summary[label]={'hp':u[2],'absorb':u[3],'effect_n':len(event),'hits':len(h)}
  if k in ('expiry','partial'):
   assert len(event)==1 and not h and 'break' not in draws and not any(z[0]=='break' for z in poses),label
   assert next(u for u in t['units'] if u[0]==1)[5]==0,label
   if k=='partial':assert len(t['burn'])==1 and 0<t['burn'][0][2]<u[3],label
   else:assert not t['burn'],label
  else:
   assert len(event)==2 and len(t['burn'])==1 and t['burn'][0][2]==0,label
   if k=='move': assert not h,label
   else:
    assert [v[0] for v in h]==[2,6,5,4] and all(math.isclose(q[1],y['init'][0]*.75) for q in h),(label,h)
    positions={q[0]:q for q in t['units']}
    assert all(positions[i][2]==1500 for i in (3,7)),label
    if k=='ward': assert h[0][2]==h[0][3] and h[0][5]>0,label
    if k=='immune': assert h[0][2]==h[0][3] and h[0][5]==0,label
   if k=='lite':assert not draws and not poses,label
   else:assert draws.count('break')>=6 and len({round(p[1]) for p in poses if p[0]=='break'})>=5,label
  if k!='lite':assert 'set' in draws and any(z[0]=='guard' for z in poses),label
 kinds[k]=kinds.get(k,0)+1
print(json.dumps(dict(cases=len(a),paired_steps=n,kinds=kinds,details=summary),indent=2))

