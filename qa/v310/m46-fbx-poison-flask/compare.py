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
  if y['fk']:C['pose']+=1
  for tag,*v in set(map(tuple,y['draws'])):
   if tag=='vial':
    lane,x0,x1,t0=v
    assert any(f[1:6]==['ability_bolt',lane,x0,x1,t0] and f[5]<=y['t']<=f[5]+f[6] for f in y['fx']),(label,i,v)
   elif tag=='poison':
    uid,lane,until,dps=v
    assert uid==2 and until>y['t']
    assert any(u[0]==uid and u[4]==lane and any(d[0:3]==['poison',dps,until] and d[4]=='af37_zehirci' and d[-1]==1 for d in u[5]) for u in y['units']),(label,i,y['units'])
   else:raise AssertionError(tag)
   C[tag]+=1
 H=bb[-1]['hits']; delta=[h[2]-h[3] for h in H]
 tags={v[0] for y in bb for v in y['draws']}
 hit=next((h for h in H if h[0]==2),None)
 z=next((d for y in bb for u in y['units'] if u[0]==2 for d in u[5] if d[4]=='af37_zehirci'),None)
 lib=any(any(f[1]=='lib' for f in y['fx']) for y in bb)
 if kind in ('full','lite','boss','origin','ward','cleanse'):
  assert hit and z and lib,(label,H,z,lib)
  assert math.isclose(z[1],7.82) and math.isclose(z[2]-hit[-1],1.8 if kind in ('boss','ward') else 3),(label,z,hit)
  assert hit[2]-hit[3]==(0 if kind=='ward' else 11),(label,hit)
  if kind=='ward':assert hit[4]>hit[5]
  if not quick:assert tags=={'vial','poison'} and ('lite'==kind or any(y['fk'] for y in bb)),(label,tags)
  assert all(not u[5] for u in bb[-1]['units'] if u[0]==2),(label,bb[-1]['units'])
 if kind in ('immune','barrier','absent','escape','range','death','stun','normal'):
  assert not z and not lib and not hit and not tags&{'poison'},(label,z,lib,hit,tags)
 if kind=='strong':
  assert not z and hit and hit[2]-hit[3]==11 and not tags&{'poison'},(label,z,hit,tags)
 if kind=='fragile':assert hit and hit[2]-hit[3]==1 and not z and not lib and not tags&{'poison'},(label,z,hit,tags)
 if kind in ('death','absent','stun','normal'):assert not tags,(label,tags)
 if kind=='death':assert not any(u[0]==1 and u[2]>0 for u in bb[-1]['units'])
 print(label,'PASS HP:',delta,'zehir:',z and z[1:3],'görsel:',sorted(tags))
print(len(A),'eşli kontrol',dict(C))
