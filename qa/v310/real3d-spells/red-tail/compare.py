from pathlib import Path
import json
from PIL import Image,ImageChops
def rows(d):return json.loads(Path(d,'result.json').read_text())['rows']
def nat(r,vis=True):return {k:v for k,v in r.items() if k not in {'crest','layer','flight','aim'} and (vis or k!='vis')}
m=dict(paired_cases=0,paired_ticks=0,paired_renders=0,same_legacy_explosion_draws=0,new_composites=0,original_flight_removals=0,aim_equal_renders=0,aim_unequal_renders=0,preview_pixels={})
for g in ('normal','low'):
 old,new=(rows(f'{g}-{v}') for v in ('old','new'))
 assert len(old)==len(new)==30
 for a,b in zip(old,new):
  assert a['key']==b['key']
  assert {k:v for k,v in a['pre'].items() if k!='atlas'}=={k:v for k,v in b['pre'].items() if k!='atlas'}
  assert len(a['tr'])==len(b['tr'])==120
  m['paired_cases']+=1
  for x,y in zip(a['tr'],b['tr']):
   assert nat(x)==nat(y),(g,a['key'],x['now'])
   assert y['layer']<=1
   m['paired_ticks']+=1;m['paired_renders']+=int(x['render'])
   m['same_legacy_explosion_draws']+=len(x['onset']);m['new_composites']+=y['layer']
   m['original_flight_removals']+=x['flight']-y['flight']
   if x['render'] and (x['aim'] or y['aim']):
    m['aim_equal_renders' if x['aim']==y['aim'] else 'aim_unequal_renders']+=1
    if abs(x['now']-10.6)<.2: assert x['aim']==y['aim'],(g,a['key'],x['now'])
 for i in (5,11,14,20,32,72):
  a,b=(Image.open(next(Path(f'{g}-{v}').glob(f'*preview-{i}.png'))).convert('RGB') for v in ('old','new'))
  m['preview_pixels'][f'{g}:{i}']=sum(x>24 for x in ImageChops.difference(a,b).convert('L').get_flattened_data())
 assert m['preview_pixels'][f'{g}:11']>1000
assert m['same_legacy_explosion_draws']>0 and m['original_flight_removals']>0
base,off,loss=(rows(d)[0]['tr'] for d in ('fallback-base','fallback','loss'))
m['captured_fallback_trace_lengths']=[len(base),len(off),len(loss)]
assert len(base)>=56 and len(off)>=56 and len(loss)==56
base,off=base[:56],off[:56]
assert all(nat(a,False)==nat(b,False) for a,b in zip(base,off))
assert all(nat(a,False)==nat(b,False) for a,b in zip(base,loss))
assert sum(b['layer'] for b in off)==0 and [r['flight'] for r in base]==[r['flight'] for r in off]
assert not any(r['layer'] for r in loss[5:13]) and any(r['layer'] for r in loss[13:22])
m['no_webgl_legacy_visual_fallback']=True;m['context_loss_recovered']=True
for source in ('hammer','prior'):
 a,b=(rows(source+'-'+d)[0]['tr'] for d in ('base','new'))
 assert len(a)==len(b)
 assert all({k:v for k,v in x.items() if k!='vis'}=={k:v for k,v in y.items() if k!='vis'} for x,y in zip(a,b))
m['unchanged_previous_three_spells']=True
print(json.dumps(m,indent=2))
