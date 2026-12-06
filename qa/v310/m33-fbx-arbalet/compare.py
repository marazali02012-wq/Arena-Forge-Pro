import json,sys,math
from pathlib import Path
prev,new=[json.loads(Path(x).read_text()) for x in sys.argv[1:3]];fast='--mechanics-only' in sys.argv
assert len(prev)==len(new)>0
def core(x):return {k:v for k,v in x.items() if k not in ('poses','fk','draws')}
steps=0
for a,b in zip(prev,new):
 tag=b['label']; k=tag.split('-')[-1]
 assert a['label']==tag and b['init']==a['init'] and len(a['trace'])==len(b['trace']),tag
 for j,(x,y) in enumerate(zip(a['trace'],b['trace'])):
  assert core(x)==core(y),(tag,j,[z for z in core(x) if x[z]!=y[z]])
  for typ,seq,x0 in y['draws']:
   assert any(f[1]==typ and f[2]==x0 and f[6]==seq for f in y['fx']),(tag,typ,seq,x0)
 steps+=len(b['trace'])
 tr=b['trace'];t=tr[-1]
 hits=[(r[0],r[2]-r[3],r[-1]) for r in t['hits']]
 events={(f[1],f[6]) for z in tr for f in z['fx']}
 draw={(f[0],f[1]) for z in tr for f in z['draws']}
 if k in ('full','lite'):
  assert [(i,d) for i,d,s in hits]==[(2,26),(2,22)],(tag,hits)
  assert 0.09<=hits[1][2]-hits[0][2]<=.13 and events=={('bolt',0),('bolt',1),('bolt_hit',0),('bolt_hit',1)},(tag,hits,events)
  assert len(t['knock'])==len(t['delay'])==1 and t['knock'][0][1]==.014 and t['delay'][0][1]==.22
  push=next(z for z in tr if z['knock'])
  target=next(q for q in push['units'] if q[0]==2)
  assert abs(target[1]-t['knock'][0][2])>.012,(tag,target,t['knock'])
 if k=='full' and not fast:
  assert draw==events,(tag,draw,events)
  assert sum(z['fk'] is not None for z in tr)>16,(tag,tr[:2])
 if k=='interrupt':
  assert len(hits)==1 and not t['knock'] and not t['delay'] and ('bolt_hit',1) not in events,(tag,hits,t['knock'],events)
 if k=='lethal':
  assert hits[0][0]==2 and hits[0][1]==1 and hits[1][0]!=2,(tag,hits)
 if k=='follow':
  assert t['delay'][0][3]-t['delay'][0][2]>.21,(tag,t['delay'])
 if k in ('normal','absent','death','stun'):
  assert not hits and not t['knock'],(tag,hits)
 if k=='lite' and not fast:
  assert not any(z['fk'] for z in tr),tag
 print(tag,hits,'knock',t['knock'],'delay',t['delay'],'draw',sorted(draw))
print(len(new),'paired cases;',steps,'identical ticks')
