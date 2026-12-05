from pathlib import Path
import json,math,sys
a,b=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
assert len(a)==len(b)
n=0;kinds={}
for x,y in zip(a,b):
 label=y['label'];k=label.rsplit('-',1)[-1];kinds[k]=kinds.get(k,0)+1
 assert label==x['label'] and x['init']==y['init'] and len(x['trace'])==len(y['trace'])
 for v,w in zip(x['trace'],y['trace']):
  assert {i:j for i,j in v.items() if i not in ('poses','draws')}=={i:j for i,j in w.items() if i not in ('poses','draws')},(label,w['t'])
  n+=1
 at=next((z for z in y['trace'] if z['fx']),None)
 t=y['trace'][-1];poses=[p for z in y['trace'] for p in z['poses']];draws=[p for z in y['trace'] for p in z['draws']]
 if k in ('normal','absent','stun'):
  assert not at and not t['hits'] and not draws,label
  if k=='normal':assert t['norm'] and len({round(u[1]) for u in poses if u[0]=='normal'})>=5,label
 else:
  assert at and len({f[0] for z in y['trace'] for f in z['fx']})==1,label
  if k=='move':assert not t['hits'],label
  else:
   assert [h[0] for h in t['hits']]==[2,6,5,4],label
   assert all(math.isclose(h[1],y['init'][0]*.78) for h in t['hits']),label
   pos={u[0]:u for u in at['units']};p0={u[0]:u for u in y['trace'][0]['units']}
   assert all(pos[u][2]==1500 for u in [3,7]),label
   if k=='full':
    for u in (2,6,5,4):
     assert pos[u][2]==1470 and math.isclose(abs(pos[u][1]-p0[u][1]),.044) and math.isclose(pos[u][4]-at['t'],.42),label
   if k=='immune': assert pos[2][2]==1500 and pos[2][4]==0 and pos[2][1]==p0[2][1]
   if k=='ward': assert pos[2][2]==1500 and math.isclose(pos[2][3],49.58)
   if k=='barrier': assert pos[2][4]==0 and pos[2][1]==p0[2][1]
  if k=='lite':assert not poses and not draws,label
  else:
   dealt=[h[0] for h in t['hits'] if h[2]>h[3]]
   assert len(draws)>4 and all(d==dealt for d in draws),label
   assert len({round(p[1]) for p in poses if p[0]=='slam'})>9,label
print(json.dumps({'cases':len(a),'paired_ticks':n,'kinds':kinds},indent=2))
