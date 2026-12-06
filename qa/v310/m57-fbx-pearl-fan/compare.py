import collections,json,math,sys
from pathlib import Path
a,b=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
fast='--mechanics-only' in sys.argv
assert len(a)==len(b) and len(a)>1
near=lambda x,y:math.isclose(x,y,abs_tol=1e-6)
count=collections.Counter()
for x,y in zip(a,b):
 assert x['label']==y['label'] and x['init']==y['init']
 label=y['label'];tag=label.split('-')[-1];count[tag]+=1
 s,n=x['trace'],y['trace'];assert len(s)==len(n)==120
 strip=lambda row:{k:v for k,v in row.items() if k!='draws'}
 assert [strip(row) for row in s]==[strip(row) for row in n],label
 assert all(not row['draws'] for row in s)
 last=n[-1];cast=last['cast'];ev=last['deflect'];launch=last['launch'];res=last['resolved'];hits=last['hits']
 openrows=[(r,z) for r in n for z in r['draws'] if z[0]=='opening']
 blows=[(r,z) for r in n for z in r['draws'] if z[0]=='shard']
 done=[e for e in ev if e[2]]
 if tag in ('normal','noShooter','range','windStun','death'):
  assert not cast and not ev and not launch and not res and not blows,label
 else:
  assert len(cast)==1 and near(cast[0][1]-cast[0][0],3),label
  assert len(launch)==len(res)==(5 if tag=='pre' else 4),label
  assert res[-1][-1]>cast[0][1] and not res[-1][-2] and not ev[-1][2],label
 for source,t,ok,prev,end,lane,pos in ev:
  assert source==2,label
  if ok:
   assert near(end-t,1.8) and t<cast[0][1] and t>=cast[0][0] and prev<=t,label
   assert any(q[-2] and near(q[-1],t) for q in res),label
   assert not any(q[1]==1 and q[4]<q[3] and near(q[-1],t) for q in hits),label
   if not fast:assert any(near(z[2],t) and z[3]==lane and near(z[4],pos) for r,z in blows),label
  else:
   assert near(prev,end),label
   assert any(q[1]==1 and q[4]<q[3] and near(q[-1],t) for q in hits),label
 if tag in ('full','lite','magic','move','melee'):
  assert [z[2] for z in ev]==[True,False,True,False],label
  assert res[0][2]==('bolt' if tag=='magic' else 'arrow'),label
  assert any(h[0]==4 and h[4]<h[3] for h in hits) == (tag=='melee'),label
 if tag=='pre':
  assert ev[0][1]<cast[0][0] and [z[2] for z in ev]==[False,True,False,True,False],label
 if tag=='stun':assert [z[2] for z in ev]==[False,False,True,False],label
 if tag=='gateAtOpen':assert not done and len(hits)==4 and all(e[3]==20 for e in ev),label
 if tag=='leave':
  assert res[0][-2] and not any(near(q[1],res[0][-1]) for q in ev),label
  assert [z[2] for z in ev]==[True,False,False] and len(hits)==2,label
 if tag=='move':
  expect=(cast[0][2]+1)%3
  assert all(ep[5]==expect for ep in ev),label
  atlas=[f for t in n for f in t['fx'] if f[1]=='sheetfx']
  assert len({f[0] for f in atlas})==1 and {f[2] for f in atlas}=={cast[0][2],expect},label
 if tag=='normal':assert hits and all(p[0]==1 and p[3]-p[4]==20 for p in hits),label
 if not fast:
  if tag in ('full','lite','magic'):
   assert len({z[3] for r,z in openrows})>=8 and len({z[4] for r,z in openrows})>=8,label
  assert not last['draws'],label
  for r,z in blows:
   _,uid,t,lane,pos,dir,kind=z
   assert uid==1 and r['t']>=t and r['t']<t+.36 and any(q[2] and near(q[1],t) and q[5]==lane and near(q[6],pos) for q in ev),label
   match=next(q for q in res if near(q[-1],t))
   shot=next(q for q in launch if near(q[0],match[3]))
   assert kind==shot[5] and dir==(1 if shot[7]>shot[6] else -1),label
print(len(a),'eşli Chromium koşusu /',sum(len(q['trace']) for q in a),'eşli oyun adımı;',dict(count))
print('Ek görseller çıkarılınca kayıtlı mermiler, gerçek isabetler, can, beklemeler ve yerleşik efekt olayları birebir.')
