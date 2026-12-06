import json,sys,math
from pathlib import Path
a,b=[json.loads(Path(x).read_text()) for x in sys.argv[1:3]];fast='--mechanics-only' in sys.argv
assert len(a)==len(b)>0
def c(r):return {k:v for k,v in r.items() if k not in ('draws','poses','fk')}
ticks=0
for o,n in zip(a,b):
 tag=n['label'];kind=tag.split('-')[-1];assert o['label']==tag and o['init']==n['init'] and len(o['trace'])==len(n['trace']),tag
 for j,(u,v) in enumerate(zip(o['trace'],n['trace'])):
  assert c(u)==c(v),(tag,j,[x for x in c(u) if u[x]!=v[x]])
  for fx,col,x in v['draws']:
   assert any(f[1]==fx and f[2]==x and f[6]==col for f in v['fx']),(tag,j,fx,col,x)
 tr=n['trace'];t=tr[-1];hits=[(h[0],h[2]-h[3]) for h in t['hits']]
 ev={(f[1],f[2],f[3],f[4],f[5]) for z in tr for f in z['fx']}
 draw={y[0] for z in tr for y in z['draws']};ticks+=len(tr)
 if kind in ('full','lite','cap','edge'):
  expected={'full':[6,2],'lite':[6,2],'edge':[6,2,5,3],'cap':[6,2,8,5]}[kind]
  if kind=='edge' and '-enemy-' in tag:expected=[6,2,5] # stock collision displaces UID3 beyond radius on red
  assert [i for i,d in hits]==expected,(tag,hits,expected)
  assert 7 not in {i for i,d in hits} and 4 not in {i for i,d in hits}
  shot=next(x for x in ev if x[0]=='ability_bolt');blast=next(x for x in ev if x[0]=='ability_burst')
  assert math.isclose(blast[1],shot[2]) and blast[3]>shot[3] and blast[-1]==.59,(tag,shot,blast)
 if kind=='full':
  assert hits==[(6,31),(2,23)],(tag,hits)
  if not fast:assert draw=={'ability_bolt','ability_burst'} and sum(z['fk'] is not None for z in tr)>17,(tag,draw)
 if kind in ('normal','absent','death','stun','move'):
  assert not hits,(tag,hits)
 if kind=='immune':
  assert all(d==0 for i,d in hits),(tag,hits)
 if kind=='lite':
  assert not any(z['fk'] for z in tr),tag
 print(tag,hits,sorted(ev),sorted(draw))
print(len(b),'paired cases;',ticks,'identical ticks')
