from pathlib import Path
import json
m={'paired_cases':0,'paired_ticks':0,'paired_frames':0,'unchanged_onset_calls':0,'ember_draws':0,'mixed_frames_shared_surface':0,'wind_frames':0}
def game(r):return {k:v for k,v in r.items() if k not in {'crest','generic','layers'}}
for g in ('normal','low'):
 old,new=(json.loads(Path(f'{g}-{v}/result.json').read_text())['rows'] for v in ('old','new'))
 assert len(old)==len(new)==25
 for a,b in zip(old,new):
  assert a['key']==b['key']
  assert {k:v for k,v in a['pre'].items() if k!='atlas'}=={k:v for k,v in b['pre'].items() if k!='atlas'}
  m['paired_cases']+=1
  assert len(a['tr'])==len(b['tr'])==306
  for x,y in zip(a['tr'],b['tr']):
   assert game(x)==game(y),(g,a['key'],x['now'])
   assert y['layers']<=1
   assert len(x['generic'])-len(y['generic'])==len(y['crest']),(g,a['key'],x['now'],x['generic'],y['generic'],y['crest'])
   m['paired_ticks']+=1;m['paired_frames']+=int(x['render'])
   m['unchanged_onset_calls']+=len(x['onset']);m['ember_draws']+=len(y['crest'])
   m['wind_frames']+=int(x['windMarks']>0)
   m['mixed_frames_shared_surface']+=int(bool(x['windMarks'] and y['crest'] and y['layers']==1))
def one(d):return json.loads(Path(d+'/result.json').read_text())['rows'][0]['tr']
base,disabled,loss=(one(d) for d in ('fallback-base','fallback','loss'))
def fallback_game(r):return {k:v for k,v in game(r).items() if k!='vis'}
assert len(base)==len(disabled)==len(loss)==66
for a,b in zip(base,disabled):
 assert fallback_game(a)==fallback_game(b)
 assert not b['layers'] and not b['crest'] and len(a['generic'])==len(b['generic'])
assert all(fallback_game(a)==fallback_game(b) for a,b in zip(base,loss))
assert not any(r['layers'] for r in loss[23:45])
assert any(r['layers'] and r['crest'] for r in loss[45:54])
m['fallback_no_composite']=True;m['context_lost_restored']=True
for a,b in zip(one('wind-base'),one('wind-new')):
 assert {k:v for k,v in a.items() if k!='vis'}=={k:v for k,v in b.items() if k!='vis'}
m['wind_only_unchanged']=True
assert m['mixed_frames_shared_surface']>0 and m['ember_draws']>0
print(json.dumps(m,indent=2))
