import json,sys,collections,math
from pathlib import Path
quick='--mechanics-only' in sys.argv;paths=sys.argv[1:3]; a,b=[json.loads(Path(x).read_text()) for x in paths]
assert len(a)==len(b)>0
counts=collections.Counter();cases=collections.Counter()
for old,new in zip(a,b):
 label=old['label'];case=label.rsplit('-',1)[-1];cases[case]+=1
 assert label==new['label'] and old['init']==new['init'],label
 ta,tb=old['trace'],new['trace'];assert len(ta)==len(tb)>0
 hit=tb[-1]['hits'];burn=tb[-1]['burn']
 recent={k:next((f for z in tb for f in z['fx'] if f[1]==k),None) for k in ('fireball','ember_ring','fire_pillar')}
 fl,rg,px=recent.values()
 for i,(u,v) in enumerate(zip(ta,tb)):
  assert {k:j for k,j in u.items() if k not in ('draws','poses','fk')}=={k:j for k,j in v.items() if k not in ('draws','poses','fk')},(label,i)
  assert not u['draws'] and not u['poses'] and u['fk'] is None
  assert v['errors']==0
  counts['steps']+=1
  for name,lane,x,val in set(map(tuple,v['draws'])):
   if name=='warning':
    assert rg and lane==rg[2] and x==rg[3] and rg[5]<=v['t']<=rg[5]+rg[6] and val>0,(label,v)
   else:
    assert name in ('release','spent') and px and lane==px[2] and x==px[3] and val==px[7] and px[5]<=v['t']<=px[5]+px[6],(label,v)
   counts[name]+=1
  if v['fk']:counts['actual_pose']+=1
 if case not in ('normal','death','stun','absent','lite'):
  assert fl and rg and px,(label,recent)
  assert math.isclose(rg[6],.65) and math.isclose(rg[7],.065)
  assert px[2:4]==rg[2:4] and math.isclose(px[5]-rg[5],.68),(label,recent)
  if not quick:
   assert any(z['fk'] for z in tb),(label,'pose missing')
   assert any(any(d[0]=='warning' for d in z['draws']) for z in tb),(label,'warning missing')
   assert any(any(d[0]=='release' for d in z['draws']) for z in tb),(label,'release missing')
 elif case=='lite':
  assert all(z['fk'] is None and not z['poses'] for z in tb)
 if case=='full':
  assert [h[2]-h[3] for h in hit]==[17,14,14,14] and [h[0] for h in hit]==[2,2,6,5],(label,hit)
  assert len(burn)==3 and all(math.isclose(x[1],2.48) and x[2]==2 and x[3]==['burn'] for x in burn)
  assert any(z['sheet'] for z in tb)
 if case=='leave':
  assert len(hit)==1 and not burn and px[7]==0,(label,hit,burn,px)
 if case=='boundary':
  assert [h[0] for h in hit]==[2,2] and len(burn)==1 and px[7]==1,(label,hit,burn,px)
 if case in ('stun','absent','normal','death'):
  assert not any(z['draws'] for z in tb) and not hit,(label,hit)
 if case=='casterdead':
  assert len(hit)==4 and len(burn)==3 and px[7]==3,(label,hit,burn,px)
 if case=='allimmune':
  assert all(h[2]==h[3] for h in hit) and all(not x[3] for x in burn),(label,hit,burn)
 print(label,'PASS',len(ta),'adım', 'HP:',[h[2]-h[3] for h in hit],'yanma:',[x[0] for x in burn if x[3]],'alan hedefleri:',px[7] if px else '-')
print(f"{len(a)} eşli motor senaryosu",dict(counts),dict(cases))
