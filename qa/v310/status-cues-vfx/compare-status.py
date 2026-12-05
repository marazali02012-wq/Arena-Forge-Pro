import json
from collections import Counter
from pathlib import Path
a,b=[json.loads(Path(p,'results.json').read_text()) for p in ['status-prev','status-next']]
keys='t phase ward event hits actor ally targets other fallen errors sheet wards impacts oldImpacts slows slowPaint statusState blocked'.split()
def state(r):return [r[k] for k in keys]
out=[]
for x,y in zip(a,b):
 assert x['mode']==y['mode'] and x['cast']==y['cast'] and x['init']==y['init']
 t,w=x['trace'],y['trace']
 assert list(map(state,t))==list(map(state,w)),y['mode']
 required=y['mode']
 if required=='immune':assert y['cast']['blocked']==0
 at=next(z for z in w if any(k['k']==required for k in z['statusPaint']))
 end=next(z for z in reversed(w) if any(k['k']==required for k in z['statusPaint']))
 area=[(z,w0) for z,w0 in zip(t,w) if any(k['k']==required for k in w0['statusPaint'])]
 best=min(area,key=lambda zw:abs(zw[1]['t']-(11.3 if required!='immune' else 10.8)))
 classes=Counter(k['k'] for k in best[1]['statusPaint'])
 assert required in classes and not w[-1]['statusPaint']
 col={'immune':'#e8fbff','buff':'#ff8338','grow':'#a6ff9c'}[required]
 if required in ('immune','grow'):
  assert any(z['color']==col for z in best[0]['rings']) and not any(z['color']==col for z in best[1]['rings'])
 out.append(dict(mode=required,source=y['cast']['source'],ticks=len(w),first=at['t'],last=end['t'],classes=classes,oldRingColors=Counter(z['color'] for z in best[0]['rings']),newRingColors=Counter(z['color'] for z in best[1]['rings']),unchanged=True))
assert len(out)==3
Path('verified-status.json').write_text(json.dumps(out,indent=2,ensure_ascii=False))
print(json.dumps(out,indent=2,ensure_ascii=False))
