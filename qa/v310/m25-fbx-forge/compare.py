from pathlib import Path
import json,math,sys
a,b=map(Path,sys.argv[1:3])
prior,next_=map(lambda p:json.loads(p.read_text()),(a,b))
assert len(prior)==len(next_)==30
by_kind={};frames=0
for old,new in zip(prior,next_):
 label=old['label'];kind=label.split('-')[-1]
 assert label==new['label'] and old['init']==new['init']
 base,test=old['trace'],new['trace']
 assert len(base)==len(test)
 for x,y in zip(base,test):
  assert {k:v for k,v in x.items() if k not in ('poses','draws')}=={k:v for k,v in y.items() if k not in ('poses','draws')},(label,x['t'])
  frames+=1
 at=next((x for x in test if x['fx']),None);last=test[-1]
 all_draws=[d for x in test for d in x['draws']];poses=[p for x in test for p in x['poses']]
 if kind in ('normal','absent','stun'):
  assert not at and not all_draws and not last['hits'] and not last['burn'],label
  if kind=='normal':
   assert last['norm'] and len({round(p[1]) for p in poses if p[0]=='jab'})>=4,label
 else:
  assert at is not None,label
  assert len({f[0] for x in test for f in x['fx']})==1,label
  recipients={u[0] for u in at['units'] if u[5]>at['t']}
  assert recipients==(set() if kind=='solo' else {10,11,12,13}),(label,recipients)
  for u in at['units']:
   if u[0] in recipients:assert u[4]==1.18 and math.isclose(u[5]-at['t'],3,abs_tol=1e-8)
  if kind=='full':
   assert last['t']>at['t']+3 and all(u[5]<last['t'] for u in last['units'])
  if kind in ('full','lite','solo','ward'):
   [[uid,n,_,_,_,_,_]]=last['hits'];assert uid==2 and math.isclose(n,new['init'][0]*.56)
   [[uid,n,d,names,t]]=last['burn'];assert uid==2 and d==2.25 and 'burn' in names and math.isclose(n,new['init'][0]*.17)
  if kind=='move':
   assert not last['hits'] and not last['burn'],(label,last['hits'])
  if kind=='immune':
   assert last['hits'][0][2]==last['hits'][0][3] and last['burn'][0][3]==[],label
  if kind=='barrier':
   assert last['burn'][0][3]==[],label
  if kind=='ward':
   h=last['hits'][0];assert h[2]==h[3] and 0<h[5]<h[4]
  if kind=='lite':assert not all_draws and not poses
  else:
   assert all_draws and all(set(d[0])==recipients and d[1] in (0,2) for d in all_draws),label
   assert len({round(p[1]) for p in poses if p[0]=='forge'})>=9,label
   if kind in ('full','solo','ward'):assert any(d[1]==2 for d in all_draws),label
   if kind in ('move','immune'):assert all(d[1]==0 for d in all_draws),label
 by_kind[kind]=by_kind.get(kind,0)+1
print(json.dumps(dict(cases=len(prior),mechanics_frames=frames,by_kind=by_kind),indent=2))
