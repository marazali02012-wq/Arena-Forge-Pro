import sys,json,math
from pathlib import Path
old,new=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]];fast='--mechanics-only' in sys.argv
assert len(old)==len(new)>0
def game(x):return {k:v for k,v in x.items() if k not in ('poses','fk','draws')}
ticks=0
for a,b in zip(old,new):
 name=b['label'];typ=name.split('-')[-1];assert a['label']==name and a['init']==b['init'] and len(a['trace'])==len(b['trace']),name
 tr=b['trace'];t=tr[-1]
 for i,(x,y) in enumerate(zip(a['trace'],tr)):
  assert game(x)==game(y),(name,i,[k for k in game(x) if x[k]!=y[k]])
  for uid in y['draws']:
   target=next(z for z in y['units'] if z[0]==uid)
   assert target[2]>0 and any(z[0]=='burn' and z[2]>y['t'] for z in target[6]),(name,i,uid,target)
 ticks+=len(tr);hits=[(h[0],h[2]-h[3]) for h in t['hits']];states={i for z in tr for i in z['draws']}
 if typ in ('full','lite'):
  assert hits==[(6,13),(2,13),(5,13)] and [h[0] for h in t['burn']]==[6,2,5],(name,hits,t['burn'])
  assert all(math.isclose(x[1],2.8) and x[2]==2.5 for x in t['burn']),name
  if not fast:
   assert states=={2,5,6},(name,states)
   if typ=='full':
    assert sum(z['fk'] is not None for z in tr)>=22
    expiry=t['burn'][0][-1]+2.5
    if len(tr)>90:
     assert any(z['t']>expiry for z in tr) and all(not z['draws'] for z in tr if z['t']>expiry)
 if typ in ('normal','stun','absent','death'):
  assert not hits and not states,(name,hits,states)
 if typ in ('immune','barrier','lethal') and not fast:
  assert 2 not in states,(name,states)
 if typ=='preburn' and not fast:
  assert 6 not in states,(name,states)
 if typ=='replace' and not fast:
  marks=[j for j,z in enumerate(tr) if any(u[0]==2 and any(b[0]=='burn' and b[4]=='mage' for b in u[6]) for u in z['units'])]
  assert marks and any(2 in x['draws'] for x in tr[:marks[0]]) and all(2 not in tr[i]['draws'] for i in marks),name
 print(name,hits,'burns',[(v[0],v[1],v[2]) for v in t['burn']],'drawn',sorted(states))
print(len(new),'paired cases;',ticks,'identical ticks')
