import sys,json,math,collections
from pathlib import Path
x,y=[json.loads(Path(a).read_text()) for a in sys.argv[1:3]]
quick='--mechanics-only'in sys.argv
assert len(x)==len(y)>0
K=collections.Counter()
for a,b in zip(x,y):
 label=a['label'];assert label==b['label'] and a['init']==b['init']
 kind=label.rsplit('-',1)[1];A,B=a['trace'],b['trace'];assert len(A)==len(B)==108
 for i,(l,r) in enumerate(zip(A,B)):
  assert {k:v for k,v in l.items() if k not in ('draws','fk','poses')}=={k:v for k,v in r.items() if k not in ('draws','fk','poses')},(label,i)
  assert not r['errors'] and not l['draws'] and l['fk'] is None
  if r['fk']:K['fk']+=1
  for uid,slow,vuln,lane in set(map(tuple,r['draws'])):
   assert uid==2 and (slow or vuln) and lane==int(label.split('-')[1])
   u=next(v for v in r['units'] if v[0]==uid)
   assert slow==(u[4]>r['t'] and u[6] in (1.12,1.3)),(label,i,u)
   assert vuln==(u[5]>r['t'] and u[7]==.12),(label,i,u)
   K['marks']+=1
  K['steps']+=1
 H=B[-1]['hits'];T=next((r for r in B if any(q[0]==2 and q[5]>r['t'] and q[7]==.12 for q in r['units'])),None)
 anymark=any(r['draws'] for r in B)
 if kind=='full':
  assert len(H)==1 and H[0][0]==2 and H[0][2]-H[0][3]==19 and T,(label,H,T)
  u=next(u for u in T['units'] if u[0]==2);assert math.isclose(u[4]-T['t'],3) and math.isclose(u[5]-T['t'],3) and u[6:8]==[1.3,.12]
  assert any(f[1]=='lib' for r in B for f in r['fx'])
  if not quick:
   assert anymark and any(r['fk'] for r in B) and not B[-1]['draws'] and not B[-1]['fk']
 if kind=='immune':
  assert len(H)==1 and H[0][2]==H[0][3] and not T and not anymark
  assert not any(f[1]=='lib' for r in B for f in r['fx'])
 if kind in ('stun','absent','death','normal'):
  assert not H and not anymark and all(not r['fx'] for r in B)
 if kind in ('stronger','barrier','fragile'):
  assert not anymark and not T
 if kind=='edge':
  assert T and next(u for u in T['units'] if u[0]==2)[6]==1.12
 if kind=='slowonly':
  assert not T and any(any(u[0]==2 and u[6]==1.3 for u in r['units']) for r in B)
  if not quick:assert anymark and all(v[1:3]==[True,False] for r in B for v in r['draws'])
 if kind=='vulnonly':
  assert T and next(u for u in T['units'] if u[0]==2)[6]==1.65
  if not quick:assert anymark and all(v[1:3]==[False,True] for r in B for v in r['draws'])
 if kind=='replace':
  assert any(any(u[0]==2 and u[6:8]==[1.77,.33] for u in r['units']) and not r['draws'] for r in B)
 if kind=='lane':
  assert not any(h[0]==2 for h in H) and not anymark
 print(label,'PASS','HP:',[h[2]-h[3] for h in H],'status:',T['t'] if T else None)
print(len(x),'eşli kontrol',dict(K))
