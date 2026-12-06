import sys,json,collections,math
from pathlib import Path
A,B=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
quick='--mechanics-only'in sys.argv
assert A and len(A)==len(B)
C=collections.Counter()
for a,b in zip(A,B):
 label=a['label'];kind=label.rsplit('-',1)[1]
 assert label==b['label'] and a['init']==b['init']
 aa,bb=a['trace'],b['trace'];assert len(aa)==len(bb)
 for i,(x,y) in enumerate(zip(aa,bb)):
  assert {k:v for k,v in x.items() if k not in ('fk','poses','draws')}=={k:v for k,v in y.items() if k not in ('fk','poses','draws')},(label,i)
  assert not y['errors'] and not x['draws'] and x['fk'] is None
  C['steps']+=1
  if y['fk']:C['pose']+=1
  for uid,tag,delta,t in set(map(tuple,y['draws'])):
   assert t<=y['t']
   if tag=='clean':
    assert math.isclose(y['t']-t,0,abs_tol=.49) and delta in ('poison','burn'),(label,i,y['draws'])
    assert all(z[0]!=delta for u in y['units'] if u[0]==uid for z in u[-1]),(label,y)
   else:
    assert tag in ('heal','splash') and delta>.5 and any(q[0]==uid and math.isclose(q[3]-q[2],delta) and q[-1]==t for q in y['burn']),(label,i,uid,tag)
   C[tag]+=1
 W=bb[-1]['burn']; healed={z[0]:z[3]-z[2] for z in W if z[3]>z[2]}; vset={(v[0],v[1],v[2]) for r in bb for v in r['draws']}; hp={u[0]:u for u in bb[-1]['units']}
 if kind=='full':
  assert healed=={10:270,11:90} and [d[0] for d in hp[10][-1]]==['burn'],(label,healed,hp[10])
  assert any(f[-1]==411 for r in bb for f in r['fx'])
  if not quick:assert {(10,'heal',270),(10,'clean','poison'),(11,'splash',90)}==vset and any(r['fk'] for r in bb),(label,vset)
 if kind in ('normal','absent','escape','death','stun'):assert not any(r['draws'] for r in bb) and not healed,(label,healed,vset)
 if kind=='death' and '--real-death' in sys.argv:
  assert 1 not in hp or hp[1][2]<=0,(label,hp.get(1))
 if kind=='nopoison':assert healed=={10:270,11:90} and not any(v[1]=='clean' for v in vset),(label,healed,vset)
 if kind=='burnonly':
  assert healed=={10:270,11:90} and not hp[10][-1]
  if not quick:assert (10,'clean','burn') in vset and (10,'clean','poison') not in vset
 if kind=='splashcap':
  assert healed=={10:270,11:6},(label,healed)
  if not quick:assert (11,'splash',6) in vset
 if kind=='fullbefore':
  assert 10 not in healed and all(v[0]!=10 or v[1]=='clean' for v in vset),(label,healed,vset)
 if kind=='otherlane':assert 11 not in healed,(label,healed)
 print(label,'PASS',healed,'görsel:',sorted(vset))
print(len(A),'eşli kontrol',dict(C))
