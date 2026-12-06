import json,sys,math
from pathlib import Path
raw,new=[json.loads(Path(x).read_text()) for x in sys.argv[1:3]]
assert len(raw)==len(new)>0
steps=0
fast="--mechanics-only" in sys.argv
def base(r):
 return {k:v for k,v in r.items() if k not in ('draws','poses','fk')}
for a,b in zip(raw,new):
 k=b['label'].split('-')[-1]
 assert a['label']==b['label'] and a['init']==b['init'],b['label']
 assert len(a['trace'])==len(b['trace'])
 for i,(x,y) in enumerate(zip(a['trace'],b['trace'])):
  assert base(x)==base(y),(b['label'],i,[k for k in base(x) if x[k]!=y[k]])
  for fx,v,mode in y['draws']:
   assert (fx=='frost_wave' and mode is None) or any(f[1]==fx and f[2]==v and f[4]==(.7 if mode=='lock' else .32) for f in y['fx']),(b['label'],i,fx,v,mode)
 steps+=len(b['trace'])
 output=b['trace'][-1]
 impacted=[(q[0],q[2]-q[3]) for q in output['hits']]
 root=set(u[0] for y in b['trace'] for u in y['units'] if u[4]>y['t'])
 modes=set(m for r in b['trace'] for _,_,m in r['draws'])
 poses=[r['fk'] for r in b['trace'] if r['fk']]
 if k in ('full','slow'):
  assert impacted==([(6,15),(2,15),(5,10)] if k=='slow' else [(6,10),(2,10),(5,10)]),(b['label'],impacted)
  assert root==({6,2} if k=='slow' else set()),(b['label'],root)
  if not fast:
   assert ('lock' in modes)==(k=='slow') and 'cold' in modes
   assert len(poses)>12 and min(p[5] for p in poses)<106,(b['label'],len(poses))
 if k in ('normal','death','lite','absent'):
  assert all(not r['draws'] and not r['poses'] and r['fk'] is None for r in b['trace']),b['label']
 if k=='boss':
  when=next(y for y in b['trace'] if any(u[0]==2 and u[4]>y['t'] for u in y['units']))
  u=next(u for u in when['units'] if u[0]==2)
  assert math.isclose(u[4]-when['t'],.315,abs_tol=1e-7),(b['label'],u)
 if k=='follow':
  a,basic,cleared=output['follow']
  assert basic>0 and abs(a-basic*1.16)<=1 and cleared==0,(b['label'],output['follow'])
 if k in ('move','stun','absent'):
  assert not impacted and not root,(b['label'],impacted,root)
 if k in ('gate','immune','barrier'):
  assert 2 not in root,(b['label'],root)
 print(b['label'],impacted,sorted(root),sorted(str(x) for x in modes),len(poses))
print(f'{len(raw)} paired cases, {steps} exact ticks')
