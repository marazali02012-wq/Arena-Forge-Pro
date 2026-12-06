from pathlib import Path
import json,sys
A,B=(json.loads((Path(f)/'result.json').read_text()) for f in sys.argv[1:3])
assert A['low']==B['low']; assert len(A['rows'])==len(B['rows'])
for a,b in zip(sorted(A['rows'],key=lambda x:x['key']),sorted(B['rows'],key=lambda x:x['key'])):
 assert a['key']==b['key'] and len(a['trace'])==len(b['trace'])
 assert {k:v for k,v in a['pre'].items() if k!='real'}=={k:v for k,v in b['pre'].items() if k!='real'}
 stats=dict(case=a['key'],low=A['low'],ticks=len(a['trace']),render=0,out=0,back=0,legacy=0,fallback=0,prior=0,dual=0,final=b['trace'][-1]['hp'][:8])
 for i,(x,y) in enumerate(zip(a['trace'],b['trace'])):
  diff={'atlas','layer','mesh','failCount','base','oldEffects'}
  assert all(x[k]==y[k] for k in x.keys()-diff),(a['key'],i,[k for k in x.keys()-diff if x[k]!=y[k]])
  if not y['render']:continue
  stats['render']+=1
  if y['mesh']:
   stats['out']+=sum(not h[0] for h in y['mesh'])
   stats['back']+=sum(h[0] for h in y['mesh'])
   if len(y['mesh'])>1:stats['dual']+=1
   if any(y['oldEffects']):stats['prior']+=1
   if not y['failCount']:assert y['layer']==1
  if len(y['atlas']):
   if not y['mesh'] or y['failCount']:
    assert x['atlas']==y['atlas'],(a['key'],i,'legacy atlas',x['atlas'],y['atlas'])
    stats['legacy']+=len(y['atlas'])
    if y['failCount'] or 'native' in sys.argv[2]:stats['fallback']+=len(y['atlas'])
  if 'native' not in sys.argv[2]:assert x['oldEffects']==y['oldEffects'],(a['key'],i,'prior atlases')
 print(json.dumps(stats,separators=(',',':')))
