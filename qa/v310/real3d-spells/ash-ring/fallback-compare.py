import json
from pathlib import Path
old=json.loads(Path('base/result.json').read_text())
keys={'zones','hp','absorb','state','cd','events','portal','casts','errors','now'}
for d in ['fallback','loss','fault']:
 b=json.loads(Path(d+'/result.json').read_text())['rows'][0];a=next(r for r in old['rows'] if b['key']==r['key'])
 if d=='fault':a=json.loads(Path('fault-base/result.json').read_text())['rows'][0]
 assert all(all(x[k]==y[k] for k in keys) for x,y in zip(a['trace'],b['trace']))
 states=b['trace']
 if d=='fault':
  f=states[26];print(d,b['key'],len(states),'tick, restored zone boundaries:',f['base'],'meteor flights:',f['flights'],'new composite:',f['layer'])
 elif d=='loss':
  print(d,b['key'],len(states),'tick, mesh before/lost/after:',bool(states[12]['mesh']),bool(states[15]['mesh']),bool(states[20]['mesh']))
 else:
  print(d,b['key'],len(states),'tick, 2D boundaries:',sum(x['base'] for x in states),'new composites:',sum(x['layer'] for x in states))
