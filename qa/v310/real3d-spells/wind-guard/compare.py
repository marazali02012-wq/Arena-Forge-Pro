from pathlib import Path
import json
from PIL import Image,ImageChops,ImageStat
m={'paired_cases':0,'paired_ticks':0,'paired_renders':0,'unchanged_original_effect_draws':0,'webgl_composites':0,'preview_pixels':{},'gpu_note':'Headless Chromium SwiftShader; not physical Android or FPS certification.'}
def flat(x):return {k:v for k,v in x.items() if k!='crest'}
for g in ('normal','low'):
 old,new=(json.loads(Path(f'{g}-{v}/result.json').read_text())['rows'] for v in ('old','new'))
 assert len(old)==len(new)==26
 for a,b in zip(old,new):
  assert a['key']==b['key']
  assert {k:v for k,v in a['pre'].items() if k!='atlas'}=={k:v for k,v in b['pre'].items() if k!='atlas'}
  m['paired_cases']+=1
  assert len(a['tr'])==len(b['tr'])==40
  for x,y in zip(a['tr'],b['tr']):
   assert flat(x)==flat(y),(g,a['key'],x['now'])
   m['paired_ticks']+=1;m['paired_renders']+=int(x['render'])
   m['unchanged_original_effect_draws']+=len(x['onset'])
   m['webgl_composites']+=len(y['crest'])
 for i in (3,9,12,17,21):
  a,b=(Image.open(next(Path(f'{g}-{v}').glob(f'*preview-{i}.png'))).convert('RGB') for v in ('old','new'))
  pix=sum(n>24 for n in ImageChops.difference(a,b).convert('L').get_flattened_data())
  m['preview_pixels'][f'{g}:{i}']=pix
 assert m['preview_pixels'][f'{g}:12']>200
 assert m['preview_pixels'][f'{g}:3']==0
base=json.loads(Path('fallback-base/result.json').read_text())['rows']
fb=json.loads(Path('fallback/result.json').read_text())['rows'][0]
a=next(x for x in base if x['key']==fb['key'])
assert all(flat(x)==flat(y) for x,y in zip(a['tr'],fb['tr']))
fallback_pixel=[]
for i in [3,9,12,17,21]:
 old,off=(Image.open(next(Path(v).glob(f'*preview-{i}.png'))).convert('RGB') for v in ('fallback-base','fallback'))
 diff=ImageChops.difference(old,off);mean=max(ImageStat.Stat(diff).mean)
 assert mean<.65,i
 fallback_pixel.append(round(mean,6))
loss=json.loads(Path('loss/result.json').read_text())['rows'][0]
assert all(flat(x)==flat(y) for x,y in zip(a['tr'],loss['tr']))
assert sum(bool(x['crest']) for x in loss['tr'][10:15])==0
assert any(x['crest'] for x in loss['tr'][15:19])
m['webgl_runtime_loss_restore']=True
m['webgl_unavailable_max_mean_rgb_error_in_5_frames']=max(fallback_pixel)
m['webgl_unavailable_composites']=sum(len(x['crest']) for x in fb['tr']);assert not m['webgl_unavailable_composites']
assert m['webgl_composites'] and m['unchanged_original_effect_draws']
print(json.dumps(m,indent=2))
