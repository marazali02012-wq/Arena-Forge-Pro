import json
from pathlib import Path
tot={'paired_cases':0,'paired_ticks':0,'paired_canvas_frames':0,'unchanged_original_spell_draws':0,'new_crest_draws':0,'generic_draws_replaced':0}
groups={}
for group in ('normal','low'):
 old,new=(json.loads(Path(f'{group}-{k}/result.json').read_text())['rows'] for k in ('old','new'))
 assert len(old)==len(new)==24
 for a,b in zip(old,new):
  assert a['key']==b['key']
  k=a['key'];tot['paired_cases']+=1
  assert {j:v for j,v in a['pre'].items() if j!='atlas'}=={j:v for j,v in b['pre'].items() if j!='atlas'}
  assert len(a['tr'])==len(b['tr'])==306
  for x,y in zip(a['tr'],b['tr']):
   tot['paired_ticks']+=1
   if x['render']:tot['paired_canvas_frames']+=1
   assert {j:v for j,v in x.items() if j not in {'generic','crest'}}=={j:v for j,v in y.items() if j not in {'generic','crest'}},(group,k,x,y)
   assert len(x['generic'])-len(y['generic'])==len(y['crest']),(group,k,x,y)
   src=list(x['generic'])
   for v in y['generic']:src.remove(v)
   tot['unchanged_original_spell_draws']+=len(x['onset'])
   tot['new_crest_draws']+=len(y['crest'])
   tot['generic_draws_replaced']+=len(src)
  if 'motion' in k:groups[group]={'motion_foe_lost_hp':min(r['hp'][3] for r in a['tr'])<700,
   'travel':abs(a['tr'][-1]['state'][0][0]-a['tr'][0]['state'][0][0])}
assert tot['unchanged_original_spell_draws']>0 and tot['new_crest_draws']>0
print(json.dumps({**tot,'movement':groups},indent=2))
