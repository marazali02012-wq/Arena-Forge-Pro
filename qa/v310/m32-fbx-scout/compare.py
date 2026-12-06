import json,sys,math
from pathlib import Path
old,new=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
partial='--partial' in sys.argv; fast='--mechanics-only' in sys.argv
assert len(old)==len(new)>0
def base(r):return {k:v for k,v in r.items() if k not in ('draws','poses','fk')}
tot=0
for a,b in zip(old,new):
 lab=b['label']; k=lab.split('-')[-1]
 assert a['label']==lab and a['init']==b['init'] and len(a['trace'])==len(b['trace']),lab
 for j,(x,y) in enumerate(zip(a['trace'],b['trace'])):
  assert base(x)==base(y),(lab,j,[f for f in base(x) if x[f]!=y[f]])
  # A local draw must be tied to its existing event.
  for kind,target,coord in y['draws']:
   assert any(f[1]==kind and f[2]==coord and f[6]==target for f in y['fx']),(lab,j,y['draws'],y['fx'])
 tot+=len(b['trace'])
 tr=b['trace']; tail=tr[-1]
 mark=[f for r in tr for f in r['fx'] if f[1]=='scout_mark']; unique=sorted({(m[6],m[4],m[5]) for m in mark})
 shots={f[0] for r in tr for f in r['fx'] if f[1]=='scout_arrow'}
 poses=[r['fk'] for r in tr if r['fk']]
 did={kind for r in tr for kind,_,_ in r['draws']}
 if k in ('full','follow','lite'):
  assert tail['hits'][0][0]==6 and tail['hits'][0][2]-tail['hits'][0][3]==23,(lab,tail['hits'])
  assert len(shots)==1 and len(unique)==1 and unique[0][0]==6 and unique[0][2]==3,(lab,shots,unique)
  assert abs(unique[0][1]-tail['hits'][0][-1])<1e-9,lab
 if k in ('full','follow') and not fast:
  assert did=={'scout_arrow','scout_mark'} and len(poses)>=13,(lab,did,len(poses))
  if len(tr)>=102:
   assert any(r["t"]>unique[0][1]+3 for r in tr),lab
   assert not any(r['draws'] for r in tr if r['t']>unique[0][1]+3),lab
 if k in ('immune','ward','lethal','move','normal','death','far','near','absent','stun'):
  assert not unique,(lab,unique,tail['hits'])
 if k=='follow':
  a,d,until=tail['follow'];assert d>0 and a>d and abs(a-d*1.15)<=2,(lab,tail['follow'])
 if k=='lite':
  assert not poses,lab
 print(lab,'hit',[(h[0],h[2]-h[3]) for h in tail['hits']],'mark',unique,'pose',len(poses),'follow',tail['follow'])
print(len(new),'paired cases;',tot,'identical ticks')
