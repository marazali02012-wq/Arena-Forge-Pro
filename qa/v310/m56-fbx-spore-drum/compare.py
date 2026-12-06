import collections,json,math,sys
from pathlib import Path
stock,new=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
fast='--mechanics-only' in sys.argv
assert len(stock)==len(new) and len(new)>1
near=lambda x,y:math.isclose(x,y,abs_tol=1e-6)
count=collections.Counter()
for a,b in zip(stock,new):
 assert a['label']==b['label'] and a['init']==b['init']
 label=b['label'];tag=label.split('-')[-1];count[tag]+=1
 x,y=a['trace'],b['trace'];assert len(x)==len(y)==96
 strip=lambda r:{k:v for k,v in r.items() if k!='draws'}
 assert [strip(q) for q in x]==[strip(q) for q in y],label
 assert all(not r['draws'] for r in x)
 last=y[-1];boosts=last['boosts'];attempted={q[0]:q for q in boosts};flow=last['flows']
 assert len(boosts)==len(attempted)<=4,label
 def unit(r,uid):return next(z for z in r['units'] if z[0]==uid)
 def mark(kind,uid=None):
  return [(r,z) for r in y for z in r['draws'] if z[0]==kind and (uid is None or z[1]==uid)]
 if tag in ('normal','death','stun','noFoe','noAlly'):
  assert not boosts and not flow and not mark('spore'),label
 elif tag=='escape':
  assert len(flow)==1 and not boosts and not mark('spore'),label
 elif tag=='oneEscape':
  assert len(boosts)==3 and 11 not in attempted and not mark('spore',11),label
 else:
  assert len(boosts)==4 and len(flow)==1,label
 for uid,value,span,ok,prev,prevEnd,valueNew,newEnd,start,nativeLane in boosts:
  assert uid not in (1,2,7,8,18),label
  assert near(value,.73) and near(span,2.7),label
  real=ok and (prev!=.73 or newEnd>prevEnd)
  if real:
   assert near(valueNew,.73) and near(newEnd-start,2.7),label
   r=next(r for r in y if r['t']>=start)
   u=unit(r,uid);base=unit(y[-1],uid)[6]
   if tag not in ('override','equalLong') or uid!=11:assert near(u[6]/base,.73), (label,u[6],base)
   if not fast:assert mark('spore',uid),label
  else:
   assert near(valueNew,prev) and near(newEnd,prevEnd) and not mark('spore',uid),label
 if not fast:
  assert not last['draws'],label
  for r,z in mark('spore'):
   _,uid,lane,pos,at,end=z;u=unit(r,uid);q=attempted[uid]
   assert u[2]>0 and lane==u[3] and near(pos,u[1]) and near(u[4],.73) and r['t']<end<=u[5] and near(at,q[8]),label
  if tag=='override':
   assert mark('spore',11) and max(r['t'] for r,z in mark('spore',11))<11.08,label
  if tag=='midMove':
   assert len({z[2] for _,z in mark('spore',11)})==2,label
  if tag in ('full','lite'):
   assert len({z[3] for _,z in mark('beat')})>=7,label
   assert any(.015<z[5]-r['t']<.08 for r,z in mark('spore',11)),label
 if tag in ('originWind','originCast'):
  assert flow[0][2]!=flow[0][3] and all(q[9]==flow[0][3] for q in boosts),label
 if tag=='cadence':
  hits=[z for z in last['norm'] if z[0]==13];assert len(hits)>=4
  assert all(any(near(b[5]-a[5],d) for d in (.72,.76)) for a,b in zip(hits[:3],hits[1:4])),(label,hits)
 if tag=='normal':assert last['norm'] and all(z[0]==1 for z in last['norm']),label
 if tag not in ('normal','cadence','death'):
  assert all(unit(row,2)[2]==1500 for row in y),label
print(len(stock),'eşli Chromium koşusu /',sum(len(q['trace']) for q in stock),'eşli oyun adımı;',dict(count))
print('Görsel işaretler hariç kaydedilen tüm mekanik zamanlar, isabet ve yerleşik olaylar birebir.')
