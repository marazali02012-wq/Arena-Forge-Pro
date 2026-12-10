import json,math,sys
from pathlib import Path
def read(path): return json.loads(Path(path).read_text())
b,c=map(read,sys.argv[1:3]); misses=[]; inside=[]
assert (len(b['runs']),len(c['runs']))==(8,8)
for o,n in zip(b['runs'],c['runs']):
 assert o['key']==n['key'] and len(o['steps'])==len(n['steps'])
 d=1 if n['team']=='ally' else -1
 for i,(r,s) in enumerate(zip(o['steps'],n['steps'])):
  assert {k:v for k,v in r.items() if k!='frames'}=={k:v for k,v in s.items() if k!='frames'},(n['key'],i,'mechanics')
  assert len(r['frames'])==len(s['frames'])==1
  x,y=r['frames'][0],s['frames'][0]
  assert {k:v for k,v in x.items() if k!='socket'}=={k:v for k,v in y.items() if k!='socket'},(n['key'],i,'core pose')
  assert math.dist(y['socket']['handL'],y['socket']['hilt'])<.00001,(n['key'],i,'hilt')
  assert all(x['socket'][p]==y['socket'][p] for p in ['head','footL','footR']),(n['key'],i,'non-hand pose')
  if n['scenario']=='walk': assert x['socket']==y['socket'],(n['key'],i,'isolated walk')
  if n['scenario']=='advance' and i and s['hp'][1]<n['steps'][i-1]['hp'][1]:
   side=d*(y['socket']['tip'][0]-y['x'])
   inside.append(round(side,3))
   if side<0: misses.append((n['key'],i,round(side,3)))
assert len(inside)==8
if misses:
 print('RED: tip still behind center on real hit (mechanics/foot/hilt exact):',misses)
 raise SystemExit(1)
jumps=[]
for o,n in zip(b['runs'],c['runs']):
 if n['scenario']=='walk':continue
 def tip(K,i):return K['steps'][i]['frames'][0]['socket']['tip']
 for start,end in [(130,160),(194,222)]:
  base=max(math.dist(tip(o,i-1),tip(o,i)) for i in range(start,end))
  actual,idx=max((math.dist(tip(n,i-1),tip(n,i)),i) for i in range(start,end))
  if actual>base+1.5:jumps.append((n['key'],idx,round(base,3),round(actual,3)))
 for i,(r,s) in enumerate(zip(o['steps'],n['steps'])):
  f,m=r['frames'][0],s['frames'][0]
  assert all(f['socket'][k]==m['socket'][k] for k in ('handL','handR','hilt')),(n['key'],i,'hands/hilt changed')
if jumps:print('RED abrupt tip displacement',jumps);raise SystemExit(2)
print('GREEN',sum(len(r['steps']) for r in b['runs']), 'mechanics and non-hand ticks; 8 live target-facing tip offsets',inside)
