import sys,json,math,collections
from pathlib import Path
A,B=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
quick='--mechanics-only'in sys.argv
assert A and len(A)==len(B),(len(A),len(B))
C=collections.Counter()
for a,b in zip(A,B):
 label=a['label'];kind=label.rsplit('-',1)[1];assert label==b['label'] and a['init']==b['init']
 aa,bb=a['trace'],b['trace'];assert len(aa)==len(bb)==114
 for i,(x,y) in enumerate(zip(aa,bb)):
  assert {k:v for k,v in x.items() if k not in ('fk','poses','draws')}=={k:v for k,v in y.items() if k not in ('fk','poses','draws')},(label,i)
  assert not y['errors'] and not x['draws'] and x['fk'] is None
  C['steps']+=1
  if y['fk']:
   assert isinstance(y['fk'],list) and y['phase'] in (1,2,3), (label,i,y['phase'])
   C['fbx']+=1
  for tag,*v in set(map(tuple,y['draws'])):
   if tag=='heal':
    uid,t,first=v
    assert uid==(1 if kind=='self' else 10) and 0<=y['t']-t<.28,(label,i,v)
    assert any(z[0]==uid and z[3]>z[2] and z[5]==t and (z[4]==1 or z[4] is None) for z in y['heals']),(label,i,v)
    if t==first:assert any(z[0]==uid and z[4]==1 and z[5]==first and z[3]>z[2] for z in y['heals'])
    if kind in ('strong','swap'):assert t==first,(label,i,v)
   elif tag=='slow':
    uid,end,duration=v
    assert uid==2 and end>y['t'] and kind not in ('immune','barrier','absent','escape','range','prior','lost','normal','death','stun'),(label,i,v)
    assert duration==(.5 if kind=='boss' else 1) and any(z[0]==uid and z[8]>=end for z in y['units']),(label,i,v)
   else:raise AssertionError(tag)
   C[tag]+=1
 u=lambda row,n:next((z for z in row['units'] if z[0]==n),None)
 heals=bb[-1]['heals'];direct=[z for z in heals if z[4]==1 and z[1] in (60.,5.92)]
 hot=[z for z in heals if z[4] is None and z[0]==(1 if kind=='self' else 10)]
 tags={v[0] for y in bb for v in y['draws']}
 slow=[(y['t'],u(y,2)[8]) for y in bb if u(y,2) and u(y,2)[8]>y['t']]
 if kind in ('normal','death','stun','lost'):
  assert not direct and not hot and not tags,(label,direct,hot[:2],tags)
 if kind=='full':
  assert len(direct)==1 and direct[0][3]-direct[0][2]==60,(label,direct)
  assert abs(sum(z[3]-z[2] for z in hot)-240)<4 and math.isclose(slow[0][1]-slow[0][0],1),(label,direct,hot[:2],slow[:2])
  if not quick:assert tags=={'slow','heal'} and len({tuple(y['fk']) for y in bb if y['fk']})>=12,(label,tags)
 if kind=='boss':assert math.isclose(slow[0][1]-slow[0][0],.5),(label,slow[:2])
 if kind in ('immune','barrier','absent','escape','range'):assert not slow and 'slow' not in tags,(label,slow[:2],tags)
 if kind=='refill':assert not direct and not hot and 'heal' not in tags,(label,direct,hot[:2],tags)
 if kind=='poison':assert math.isclose(direct[0][3]-direct[0][2],42) and sum(z[3]-z[2] for z in hot)<180,(label,direct,hot[:2])
 if kind=='self':assert len(direct)==1 and direct[0][0]==1 and math.isclose(direct[0][1],5.92),(label,direct)
 if kind=='lite':assert all(not y['fk'] for y in bb)
 if kind=='normal':assert bb[-1]['norm'],(label,bb[-1]['norm'])
 print(label,'PASS','ilk=',[round(z[3]-z[2],2) for z in direct],'hot=',round(sum(z[3]-z[2] for z in hot),2),'slow=',round(slow[0][1]-slow[0][0],2) if slow else 0,'draw=',sorted(tags))
print(len(A),'eşli kontrol',dict(C))
