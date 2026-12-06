from pathlib import Path
import json
from PIL import Image,ImageChops
def rows(d):return json.loads(Path(d,'result.json').read_text())['rows']
def native(r,vis=True):return {k:v for k,v in r.items() if k not in {'crest','layer'} and (vis or k!='vis')}
m=dict(paired_cases=0,paired_ticks=0,paired_renders=0,legacy_impact_atlas_calls=0,new_composites=0,main_and_flank_damage={},preview_pixels={})
for g in ('normal','low'):
 old,new=(rows(f'{g}-{v}') for v in ('old','new'))
 assert len(old)==len(new)==30
 for a,b in zip(old,new):
  assert a['key']==b['key']
  assert {k:v for k,v in a['pre'].items() if k!='atlas'}=={k:v for k,v in b['pre'].items() if k!='atlas'}
  assert len(a['tr'])==len(b['tr'])==47
  m['paired_cases']+=1
  for x,y in zip(a['tr'],b['tr']):
   assert native(x)==native(y),(g,a['key'],x['now'])
   assert y['layer']<=1
   m['paired_ticks']+=1;m['paired_renders']+=int(x['render'])
   m['legacy_impact_atlas_calls']+=len(x['onset']);m['new_composites']+=y['layer']
  if a['key'].endswith('-preview'):
   t=next(x for x in a['tr'] if x['hits'])
   m['main_and_flank_damage'][f'{g}:{a["key"]}']={'hp':t['hp'],'stunned':[i for i,x in enumerate(t['marks']) if x>t['now']]}
 for i in (4,8,12,18):
  a,b=(Image.open(next(Path(f'{g}-{v}').glob(f'*preview-{i}.png'))).convert('RGB') for v in ('old','new'))
  m['preview_pixels'][f'{g}:{i}']=sum(x>24 for x in ImageChops.difference(a,b).convert('L').get_flattened_data())
 assert m['preview_pixels'][f'{g}:4']>1800
base,off,loss=(rows(d)[0]['tr'] for d in ('fallback-base','fallback','loss'))
assert all(native(a,False)==native(b,False) for a,b in zip(base,off))
assert all(native(a,False)==native(b,False) for a,b in zip(base,loss))
assert sum(b['layer'] for b in off)==0
assert not any(b['layer'] for b in loss[5:13]) and any(b['layer'] for b in loss[13:17])
m['no_webgl_legacy_visual_fallback']=True;m['context_loss_recovered']=True
aa,bb=(rows(d)[0]['tr'] for d in ('prev-base','prev-new'))
assert len(aa)==len(bb)==66
assert all({k:v for k,v in a.items() if k!='vis'}=={k:v for k,v in b.items() if k!='vis'} for a,b in zip(aa,bb))
assert any(a['windMarks'] and a['crest'] and a['layers']==1 for a in aa)
m['previous_two_effects_shared_layer_unchanged']=True
print(json.dumps(m,indent=2))
