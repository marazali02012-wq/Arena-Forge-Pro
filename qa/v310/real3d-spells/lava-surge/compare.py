from pathlib import Path
import json,sys
o,n=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
assert n['low']==o['low']
assert [r['key'] for r in o['rows']]==[r['key'] for r in n['rows']]
metrics=dict(cases=0,ticks=0,draws=0,charge=0,surge=0,stockAtlas=0,double=0,stockCharge=0)
skip={'mesh','base','layer','failCount'}
for b,c in zip(o['rows'],n['rows']):
 assert len(b['trace'])==len(c['trace'])
 metrics['cases']+=1
 assert {i:j for i,j in b['pre'].items() if i!='real'}=={i:j for i,j in c['pre'].items() if i!='real'},b['key']
 for i,(x,y) in enumerate(zip(b['trace'],c['trace'])):
  diff={k:(x[k],y[k]) for k in x if k not in skip and x[k]!=y[k]}
  assert not diff,(b['key'],i,diff)
  if 'NOCHECK_FALLBACK' not in sys.argv:
   assert x['base']>=y['base'] and x['base']-y['base']==sum(m[4] for m in y['mesh']),(b['key'],i,x['base'],y['base'],y['mesh'])
  metrics['ticks']+=1
  metrics['draws']+=x['render']
  metrics['charge']+=sum(m[4] for m in y['mesh'])
  metrics['surge']+=sum(not m[4] for m in y['mesh'])
  metrics['stockAtlas']+=len(x['atlas'])
  metrics['double']+=int(len(y['mesh'])>1)
  metrics['stockCharge']+=x['base']
print(json.dumps(metrics))
