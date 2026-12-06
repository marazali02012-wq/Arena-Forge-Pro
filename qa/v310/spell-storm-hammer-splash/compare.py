import json
from pathlib import Path
m={'paired_cases':0,'paired_ticks':0,'paired_canvas_frames':0,'unchanged_hammer_draws':0,'new_splash_draws':0,'preview':{}}
for g in ('normal','low'):
 a,b=(json.loads(Path(f'{g}-{v}/result.json').read_text())['rows'] for v in ('old','new'))
 assert len(a)==len(b)==28
 for o,n in zip(a,b):
  assert o['key']==n['key']
  assert {k:v for k,v in o['pre'].items() if k!='atlas'}=={k:v for k,v in n['pre'].items() if k!='atlas'}
  m['paired_cases']+=1
  assert len(o['tr'])==len(n['tr'])==66
  for x,y in zip(o['tr'],n['tr']):
   assert {k:v for k,v in x.items() if k!='crest'}=={k:v for k,v in y.items() if k!='crest'},(g,o['key'],x['now'])
   m['paired_ticks']+=1
   m['paired_canvas_frames']+=int(x['render'])
   m['unchanged_hammer_draws']+=len(x['onset'])
   m['new_splash_draws']+=len(y['crest'])
  if o['key'].endswith('preview'):
   hit=next(x for x in o['tr'] if x['hits'])
   m['preview'][f'{g}/{o["key"]}']={'hp':hit['hp'],'stun_indices':[i for i,v in enumerate(hit['marks']) if v>hit['now']]}
assert m['unchanged_hammer_draws']>0 and m['new_splash_draws']>0
print(json.dumps(m,indent=2))
