import json
from pathlib import Path
a=json.loads(Path('base/result.json').read_text())['rows']
keys={'now','dots','casts','hp','absorb','pos','cd','events','portal','errors'}
for d in ['fallback','loss','fault']:
 target=json.loads(Path(d+'/result.json').read_text())['rows'][0]
 old=next(x for x in a if x['key']==target['key']) if d!='fault' else json.loads(Path('fault-base/result.json').read_text())['rows'][0]
 x,y=old['trace'][:len(target['trace'])],target['trace']
 assert len(x)==len(y)==46
 assert all(all(r[k]==s[k] for k in keys) for r,s in zip(x,y)),d
 if d=='loss':
  assert y[2]['mesh'] and not y[3]['mesh'] and y[3]['base'] and y[5]['mesh']
 elif d=='fallback':
  assert not any(t['mesh'] or t['layer'] for t in y) and sum(t['base'] for t in y)==7
 else:
  assert y[3]['base'] and y[3]['oldEffects'][1] and y[3]['failCount']==1 and y[3]['layer']==0
 print(d,len(y),'real ticks', 'base@3=',y[3]['base'],'meteor@3=',y[3]['oldEffects'][1],'newComposite@3=',y[3]['layer'])
