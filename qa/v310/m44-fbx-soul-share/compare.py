import sys,json,math,collections
from pathlib import Path
A,B=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
quick='--mechanics-only'in sys.argv
assert A and len(A)==len(B),(len(A),len(B))
C=collections.Counter()
for a,b in zip(A,B):
 label=a['label'];kind=label.rsplit('-',1)[1];assert label==b['label'] and a['init']==b['init']
 aa,bb=a['trace'],b['trace'];assert len(aa)==len(bb)
 for i,(x,y) in enumerate(zip(aa,bb)):
  assert {k:v for k,v in x.items() if k not in ('fk','poses','draws')}=={k:v for k,v in y.items() if k not in ('fk','poses','draws')},(label,i)
  assert not y['errors'] and not x['draws'] and x['fk'] is None
  C['steps']+=1
  if y['fk']:C['pose']+=1
  for k,*row in set(map(tuple,y['draws'])):
   if k=='flight':
    lane,start,owner,p=row
    assert str(lane)==label.split('-')[1] and owner==1 and 0<=p<=1
    assert any(s[0]==start and not s[4] and s[3]>y['t'] for s in y['souls']),(label,i,row,y['souls'])
   elif k=='heal':
    uid,owner,t=row
    assert owner==1 and any(h[0]==uid and h[3]>h[2] and h[-1]==t for h in y['burn'])
   elif k=='summon':
    uid,owner,t=row
    assert owner==1 and any(s[0]==uid and s[-1]==owner for s in y['summons'])
   else:raise AssertionError(k)
   C[k]+=1
 W=bb[-1]['burn'];healed={u[0]:u[3]-u[2] for u in W if u[3]>u[2]}
 first=next((z for z in bb if any(q[4] for q in z['souls'])),None)
 tags={v[0] for y in bb for v in y['draws']};summon=next((z for z in bb if z['summons']),None)
 if kind=='full':
  assert healed=={10:240} and first and not summon,(label,healed,first,summon)
  assert any(z['sheet'] for z in bb)
  if not quick:assert tags=={'flight','heal'} and any(z['fk'] for z in bb),(label,tags)
 if kind=='summon':
  assert not healed and first and summon and summon['t']==first['t'],(label,healed,first,summon)
  assert len(summon['summons'])==1 and summon['summons'][0][1]=='af37_iskelet_savasci'
  if not quick:assert tags=={'flight','summon'} and any(z['fk'] for z in bb),(label,tags)
  if len(bb)>=216:
   prev=next(z for z in reversed(bb) if z['summons']);after=next(z for z in bb if z['t']>prev['t'])
   assert math.isclose(after["t"]-summon["t"],7,abs_tol=.06) and not bb[-1]['summons'],(prev['t'],after['t'],summon['t'])
 if kind in ('absent','bossdead','friendly','stun','death','normal','expire','claimed','outofrange','summoncap'):
  assert not healed and not(tags&{'summon','heal'}),(label,healed,tags)
  if kind!='summoncap':assert not summon
  else:assert all(len(z['summons'])==2 and all(v[0] in (10,11) for v in z['summons']) for z in bb),(label,bb[-1]['summons'])
  if kind not in ('claimed','normal','death','stun'):assert not first,(label,first)
 print(label,'PASS',healed,'çağırma:',bool(summon),'işaret:',sorted(tags))
print(len(A),'eşli kontrol',dict(C))
