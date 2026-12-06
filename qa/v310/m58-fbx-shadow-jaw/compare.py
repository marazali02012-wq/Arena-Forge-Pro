import collections,json,math,sys
from pathlib import Path
a,b=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
fast='--mechanics-only' in sys.argv
assert len(a)==len(b) and len(a)>1
near=lambda x,y:math.isclose(x,y,abs_tol=1e-6)
counts=collections.Counter()
for x,y in zip(a,b):
 assert x['label']==y['label'] and x['init']==y['init']
 label=y['label'];tag=label.split('-')[-1];counts[tag]+=1
 a1,b1=x['trace'],y['trace'];assert len(a1)==len(b1)==90
 strip=lambda q:{k:v for k,v in q.items() if k not in ('draws','poses','fk')}
 assert [strip(z) for z in a1]==[strip(z) for z in b1],label
 last=b1[-1];pulls=last['pulls'];hits=last['hits']
 def marks(k):return [(r,z) for r in b1 for z in r['draws'] if z[0]==k]
 if tag in ('full','lite','near','heavy','shield','midEscape','midStun','midBoth'):
  assert len(pulls)==1 and pulls[0][4] and near(pulls[0][3],.33),label
 else:assert not any(p[4] for p in pulls),label
 if tag in ('full','lite','near','heavy','shield'):
  assert len(hits)==1 and near(hits[0][1],16.12),label
  h=hits[0];p=pulls[0]
  assert near(h[6]-p[5],0 if tag=='near' else .36),label
  if tag=='shield':assert h[2]==h[3] and near(h[4]-h[5],16.12),label
  else:assert h[2]-h[3]==16,label
  if not fast:assert marks('bite') and all(z[5]==(tag=='shield') for _,z in marks('bite')),label
 else:
  assert not hits and not marks('bite'),label
 active=[(r,u) for r in b1 for u in r['units'] if u[0]==2 and u[8]==1]
 if tag in ('full','lite','near','shield'):
  assert active and all(near(u[9]-hits[0][6],1.58) for r,u in active),label
  if not fast:assert marks('hold'),label
 else:assert not active and not marks('hold'),label
 if tag=='normal':assert last['norm'],label
 if not fast:
  for r,z in marks('pull'):
   _,uid,lane,x,start,end,frame=z
   u=next(v for v in r['units'] if v[0]==uid)
   assert u[2]>0 and near(u[1],x) and u[4]==lane and near(u[5],end) and start<=r['t']<end,label
  for r,z in marks('hold'):
   _,uid,lane,x,end=z
   u=next(v for v in r['units'] if v[0]==uid)
   assert u[8]==1 and u[9]==end and r['t']<end and u[4]==lane and near(u[1],x),label
  if tag in ('full','lite'):assert marks('pull') and len({z[6] for r,z in marks('pull')})>=5,label
  if tag=='near':assert not marks('pull'),label
  if tag in ('midEscape','midStun','midBoth'):assert marks('pull') and max(r['t'] for r,z in marks('pull')) < pulls[0][5]+.20,label
  assert not last['draws'] and not any(any(x[0]=='bite' and x[1]==z[1] for x in row['draws']) for row,z in marks('hold')),label
print(len(a),'eşli Chromium koşusu /',sum(len(z['trace']) for z in a),'eşli oyun adımı;',dict(counts))
print('Görsel ekler çıkarılınca çekiş, can, kalkan, yakalama ve mevcut efekt kaydı birebir.')
