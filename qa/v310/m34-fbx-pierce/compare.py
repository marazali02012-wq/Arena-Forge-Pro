import json,sys,math
from pathlib import Path
o,n=[json.loads(Path(x).read_text()) for x in sys.argv[1:3]];fast='--mechanics-only' in sys.argv
assert len(o)==len(n)>0
def mechanics(r):return {k:v for k,v in r.items() if k not in ('draws','poses','fk')}
steps=0
for a,b in zip(o,n):
 tag=b['label'];k=tag.split('-')[-1]
 assert a['label']==tag and a['init']==b['init'] and len(a['trace'])==len(b['trace']),tag
 for i,(x,y) in enumerate(zip(a['trace'],b['trace'])):
  assert mechanics(x)==mechanics(y),(tag,i,[q for q in mechanics(x) if x[q]!=y[q]])
  for fx,kind,foot in y['draws']:
   assert any(f[1]==fx and f[2]==foot and f[6]==kind for f in y['fx']),(tag,i,fx,kind,foot)
 steps+=len(b['trace'])
 tr=b['trace'];last=tr[-1];hits=last['hits'];draws={x[0] for z in tr for x in z['draws']}
 if k in ('full','lite','light'):
  assert len(hits)==1 and hits[0][0]==(6 if k=='light' else 2) and bool(hits[0][-2])==(k!='light'),(tag,hits)
  assert math.isclose(hits[0][-1],.65) and hits[0][2]-hits[0][3]==41
 if k in ('full','light') and not fast:
  assert draws=={'ability_bolt','ability_burst'} and sum(z['fk'] is not None for z in tr)>15,(tag,draws)
 if k=='ward':
  assert len(hits)==1 and hits[0][0]==2 and hits[0][4]>hits[0][5] and hits[0][2]==hits[0][3],(tag,hits)
 if k in ('normal','absent','stun','death'):
  assert not hits,(tag,hits)
 if k=='immune':
  if not fast: assert "ability_burst" not in draws,(tag,draws)
  assert not hits or (hits[0][2]==hits[0][3] and hits[0][4]==hits[0][5]),(tag,hits)
 if k=='lethal':
  assert len(hits)==1 and hits[0][3]==0,(tag,hits)
 if k=='lite':
  assert not any(z['fk'] for z in tr)
 print(tag,[(h[0],h[2]-h[3],h[4]-h[5],h[-2],h[-1]) for h in hits],sorted(draws))
print(len(n),'paired cases;',steps,'identical ticks')
