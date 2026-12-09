"""Compare the controlled combat and summarize the natural runs without conflating them."""
import json
from pathlib import Path
load=lambda p:json.loads(Path(p).read_text())
a=load('../q06-boss-contact/v2-after/results.json')
b=load('controlled/results.json')
assert len(a['rows'])==len(b['rows'])==18 and not a['errors'] and not b['errors']
strip=lambda q:{k:v for k,v in q.items() if k not in ('poseSample','after')}
pose=lambda q:{k:v for k,v in q.items() if k not in ('smallPaint','shift','walk')}
visual=[]
for x,y in zip(a['rows'],b['rows']):
 assert strip(x)==strip(y) and pose(x.get('after',{}))==pose(y.get('after',{}))
 assert [pose(q) for q in x.get('poseSample',[])]==[pose(q) for q in y.get('poseSample',[])]
 for l,r in [(x.get('after',{}),y.get('after',{}))]+list(zip(x.get('poseSample',[]),y.get('poseSample',[]))):
  if l.get('walk')!=r.get('walk'):visual.append([y['width'],y['start']['mode'],l.get('walk'),r.get('walk')])
natural=[]
for phase in ('after','guarded'):
 for w in (740,800):
  folder=f'{phase}-{w}'
  x=load(f'{folder}/result.json');r=x['rows'][0];q=r['observed'];t=r.pop('trace')
  assert not r['errors'] and len(r['results'])==1 and r['results'][0]['v']=='win'
  assert r['after']['floor']==6 and r['after']['credits']-r['before']['credits']==260
  vals=[abs(s[4]) for s in t if s[1]=='afn_alize_bicakli']
  if phase=='guarded':assert q['shift']<=8.64 and all(v==0 for v in vals)
  natural.append({'phase':phase,'sha':x['sha256'],'exit':int(Path(folder+'.exit').read_text()),'alize_frames':len(vals),'alize_max_px':max(vals,default=None),**r})
print(json.dumps({'controlled':18,'controlled_mechanics_equal':True,'controlled_boss_visual_walk_blend_differences':visual,'natural':natural},ensure_ascii=False,indent=1))
