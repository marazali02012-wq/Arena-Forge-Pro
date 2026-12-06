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
  for idx,lane,x0,owner,uid,born in set(map(tuple,y['draws'])):
   assert owner==1 and idx in (0,1) and str(lane)==label.split('-')[1] and born<=y['t']<=born+.55
   same=[v for v in y['summons'] if v[0]==uid and v[1]=='af37_iskelet_savasci' and v[4]==owner]
   assert len(same)==1 and math.isclose(same[0][5]-born,8),(label,i,y['draws'],same)
   C['birth']+=1
 births=[z for z in bb if any(v[1]=='af37_iskelet_savasci' and v[4]==1 for v in z['summons'])]
 start=births[0] if births else None
 size=sum(v[1]=='af37_iskelet_savasci' and v[4]==1 for v in start['summons']) if start else 0
 marks={v[0] for z in bb for v in z['draws']}
 hits=[h for h in bb[-1]['norm'] if h[-1]]
 if kind in ('full','single','lite'):
  assert size==(1 if kind=='single' else 2),(label,size)
  assert all(v[3]>0 and math.isclose(v[5]-start['t'],8) for v in start['summons'] if v[1]=='af37_iskelet_savasci' and v[4]==1)
  assert len({round(v[2],5) for v in start['summons'] if v[1]=='af37_iskelet_savasci' and v[4]==1})==size
  if len(bb)>=240:
   assert not any(v[1]=='af37_iskelet_savasci' and v[4]==1 for v in bb[-1]['summons']) and hits,(label,hits,bb[-1]['summons'])
   cutoff=next(z for z in bb if z['t']>births[-1]['t'])
   assert math.isclose(cutoff['t']-start['t'],8,abs_tol=.07),(label,cutoff['t'],start['t'])
  if not quick and kind!='lite':assert marks==set(range(size)) and any(z['fk'] for z in bb),(label,marks)
 if kind in ('cap','ownpre','absent','stun','lane','normal','death'):
  assert size==0 and not marks,(label,size,marks)
 print(label,'PASS ruh:',size,'hasar:',[h[2]-h[3] for h in hits], 'görsel:',sorted(marks))
print(len(A),'eşli kontrol',dict(C))
