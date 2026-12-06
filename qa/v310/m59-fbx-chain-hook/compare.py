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
 assert all(not r['draws'] for r in a1)
 last=b1[-1];pulls=last['pulls'];hits=last['hits'];dels=last['delays']
 def marks(k):return [(r,z) for r in b1 for z in r['draws'] if z[0]==k]
 finished=('full','lite','heavy','shield','blocker')
 aborted=('midEscape','midStun','midBoth')
 if tag in (*finished,*aborted):
  assert len(pulls)==1 and pulls[0][4] and near(pulls[0][3],.32),label
  assert any(f[1]=='lib' for r in b1 for f in r['fx']),label
 else:
  assert not any(q[4] for q in pulls) and not marks('reel'),label
  assert not any(f[1]=='lib' for r in b1 for f in r['fx']),label
 if tag in finished:
  assert len(hits)==len(dels)==1,label
  p=pulls[0];h=hits[0]
  assert near(h[6]-p[5],.36) and near(h[1],27.36) and near(dels[0][1],.22),label
  assert h[0]==(4 if tag=='blocker' else 2) and dels[0][0]==h[0],label
  if tag=='shield':assert h[2]==h[3] and near(h[4]-h[5],27.36),label
  else:assert h[2]-h[3]==27,label
  if not fast:assert marks('reel') and marks('strike') and all(z[5]==(tag=='shield') for r,z in marks('strike')),label
 else:assert not hits and not dels and not marks('strike'),label
 if tag in ('boss','immune','barrier','empty','near','notarget','death','stun','normal'):
  assert not last['flows'] and not marks('flight'),label
 if tag=='normal':assert last['norm'],label
 if not fast:
  for r,z in marks('flight'):
   _,uid,lane,x,i,n,at,end=z
   f=r['nativeFlight'];actor=next(u for u in r['units'] if u[0]==uid)
   assert uid==1 and f and f[0]==actor[4]==lane and near(f[2],x) and f[3]==at and f[4]==end and at<=r['t']<end and 1<n<=14,label
  for r,z in marks('reel'):
   _,uid,lane,x,i,n,at,end=z;u=next(u for u in r['units'] if u[0]==uid)
   assert u[2]>0 and u[4]==lane and near(u[1],x) and u[5]==end and at<=r['t']<end and 1<n<=14,label
  if tag in ('full','lite'):assert len({z[4] for r,z in marks('flight')})>=4 and len({z[4] for r,z in marks('reel')})>=3,label
  if tag in aborted:assert marks('reel') and max(r['t'] for r,z in marks('reel'))<pulls[0][5]+.20,label
  assert not last['draws'],label
print(len(a),'eşli Chromium koşusu /',sum(len(z['trace']) for z in a),'eşli oyun adımı;',dict(counts))
print('Ek görseller hariç uçuş, gerçek çarpışma, HP/kalkan, çekiş, bekleme ve yerleşik efektler aynı.')
