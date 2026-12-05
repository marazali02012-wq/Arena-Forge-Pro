from pathlib import Path
import json,math,sys
def load(d):return json.loads(Path(d,'results.json').read_text())
a,b,low_a,low_b,sa,sb=map(load,sys.argv[1:])
sa,sb=sa['base'],sb['candidate']
assert len(a)==len(b)==10 and len(low_a)==len(low_b)==1 and len(sa)==len(sb)==6
dims={'fbx','angle','tip','paints'}
metrics=[]
for orig,new in zip(a,b):
 assert orig['label']==new['label']
 phases=[];first=[]
 for x,y in zip(orig['trace'],new['trace']):
  assert {k:v for k,v in x.items() if k not in dims}=={k:v for k,v in y.items() if k not in dims},new['label']
  filterart=lambda r:[p for p in r['paints'] if p['type'] not in ('oldSteel','volume')]
  assert filterart(x)==filterart(y),new['label']
  faces=[p for p in y['paints'] if p['type']=='volume']
  damages=[h for h in y['normal'] if h['before']>h['after'] and h['uid']==y['target']['uid']]
  if y['fbx']:phases.append(y['t'])
  if faces:
   assert new['mode'] in ('basic','lethal'),new['label']
   assert len(faces)<=30 and not any(p['type']=='oldSteel' for p in y['paints'])
   assert any(0<=y['t']-h['t']<=.20+1e-8 for h in damages)
   assert all(p['flip']==(1 if new['team']=='ally' else -1) and all(math.isfinite(z) for v in p['poly'] for z in v) for p in faces)
   if damages[-1]['t']==y['t']:
    assert y['fbx'] and y['tip'],new['label']
    first.append(round(math.dist(y['tip'],(faces[0]['x'],faces[0]['y'])),3))
 if new['mode']=='basic':assert len(first)>=2 and phases,new['label']
 if new['mode']=='other':assert not phases
 metrics.append({'case':new['label'],'fbxTicks':len(phases),'damage':[x['before']-x['after'] for x in new['trace'][-1]['normal']],
                 'firstFrameTipToEffectPx':first,'draws':sum(p['type']=='volume' for r in new['trace'] for p in r['paints'])})
for a,b in zip(low_a[0]['trace'],low_b[0]['trace']):
 old=[x for x in a['paints'] if x['type']=='oldSteel'];new=[x for x in b['paints'] if x['type']=='oldSteel']
 assert len(old)==len(new)
 for x,y in zip(old,new):
  assert x['a']==y['a'] and x['flip']==y['flip'] and math.hypot(x['x']-y['x'],x['y']-y['y'])<=2.01
 assert not any(x['type']=='volume' for x in b['paints'])
 assert a['normal']==b['normal']
squad=[]
for a,b in zip(sa,sb):
 assert a['label']==b['label'] and a['init']==b['init']
 fields={'basic','grips'}
 for x,y in zip(a['trace'],b['trace']):
  assert {k:v for k,v in x.items() if k not in fields}=={k:v for k,v in y.items() if k not in fields},(a['label'],x['t'])
  if x['phases'][0] and x['grips'][0]:
   assert x['grips'][0]==y['grips'][0],(a['label'],x['t'])
 squad.append({'case':a['label'],'ticks':len(a['trace']),'specialFrames':sum(len(x['paint']) for x in b['trace']),'specialHits':[h['before']-h['after'] for h in b['trace'][-1]['hits'] if h['kind']=='skill']})
print(json.dumps({'normal':metrics,'normalPairedTicks':sum(len(v['trace'])for v in low_a)*10,'lowFallbackTicks':len(low_a[0]['trace']),'squad':squad},indent=2))
