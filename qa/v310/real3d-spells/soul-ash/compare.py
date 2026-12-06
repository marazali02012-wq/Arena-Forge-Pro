import json,sys
from pathlib import Path
old,new=map(Path,sys.argv[1:3]);A=json.loads((old/'result.json').read_text());B=json.loads((new/'result.json').read_text())
assert A['low']==B['low'] and len(A['rows'])==len(B['rows'])
render=fallback=draws=ticks=prior=opening=cap=0
for a,b in zip(sorted(A['rows'],key=lambda x:x['key']),sorted(B['rows'],key=lambda x:x['key'])):
 assert a['key']==b['key'] and len(a['trace'])==len(b['trace'])
 assert {k:v for k,v in a['pre'].items() if k!='real'}=={k:v for k,v in b['pre'].items() if k!='real'}
 result=dict(case=a['key'],low=A['low'],ticks=len(a['trace']),render=0,mesh=0,opening=0,cap=0,prior=0,fallback=0,peak=0,final=b['trace'][-1]['hp'][:6])
 for i,(x,y) in enumerate(zip(a['trace'],b['trace'])):
  diff={'atlas','layer','mesh','failCount','base','oldEffects'}
  assert all(x[k]==y[k] for k in x.keys()-diff),(a['key'],i,[k for k in x.keys()-diff if x[k]!=y[k]])
  if not x['render']:continue
  result['render']+=1
  if y['failCount'] or ('NATIVE' in str(new) and not y['mesh']):
   assert x['atlas']==y['atlas'],(a['key'],i,'native fallback',x['atlas'],y['atlas'])
   result['fallback']+=bool(y['atlas'])
  if not y['mesh']:
   assert x['atlas']==y['atlas'],(a['key'],i,'old atlas non-mesh')
   if x['atlas'] and not y['eligible']:result['opening']+=len(x['atlas'])
  if y['mesh'] and not y['failCount']:
   assert len(x['atlas'])==len(y['atlas'])+len(y['mesh']),(a['key'],i,'visual replacement count',len(x['atlas']),len(y['atlas']),len(y['mesh']))
   assert y['layer']==1 and x['oldEffects']==y['oldEffects'],(a['key'],i,'prior sprite overlap')
  result['mesh']+=len(y['mesh'])
  if y['mesh'] and y['oldEffects'][1]>0:result['prior']+=1
  if y['mesh'] and y['atlas'] and len(y['eligible'])>len(y['mesh']):result['cap']+=1
  result['peak']=max(result['peak'],len(y['mesh']))
 print(json.dumps(result,separators=(',',':')))
