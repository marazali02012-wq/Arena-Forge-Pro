"""Check projected floor plane displacement and preserve actual game evidence."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageChops
import json,sys,itertools
base,new,out=map(Path,sys.argv[1:])
B,C=[json.loads((d/'checks.json').read_text()) for d in (base,new)]
def summary(case):
 points=[]
 for i,r in enumerate(case['rows']):
  p=r['paint'][-1] if r['paint'] else None
  points.append((i,p if p and p['state']=='walk' and not p['extraPose'] else None))
 spans=[]
 for k,g in itertools.groupby(points,key=lambda z:(z[1]['frame'],z[1]['direction']) if z[1] else None):
  run=list(g)
  if not k or len(run)<2:continue
  ps=[p for _,p in run]
  xx=[p['x']-p['plant'] for p in ps]
  yy=[p['y'] for p in ps];sz=[p['px'] for p in ps]
  if max(yy)-min(yy)>.25 or max(sz)-min(sz)>.25:continue
  spans.append(max(xx)-min(xx))
 assert len(spans)>8
 return round(max(spans),3),len(spans)
assert len(B['runs'])==len(C['runs'])==12 and B['atlas']==C['atlas']
result=[]
for a,b in zip(B['runs'],C['runs'],strict=True):
 w,t,l=a['width'],a['team'],a['lane'];assert (w,t,l)==(b['width'],b['team'],b['lane'])
 for u,v in zip(a['rows'],b['rows'],strict=True):
  assert {k:val for k,val in u.items() if k!='paint'}=={k:val for k,val in v.items() if k!='paint'}
  assert [{k:val for k,val in z.items() if k!='plant'} for z in u['paint']]==[{k:val for k,val in z.items() if k!='plant'} for z in v['paint']]
  assert all(abs(x['plant'])<=4.5001 for x in v['paint'])
 x,n=summary(a);y,m=summary(b)
 result.append(dict(width=w,team=t,lane=l,before=x,after=y,holds=m))
 assert n==m and y<x*.65,(w,t,l,x,y)
 if (w,t,l) in ((740,'ally',0),(800,'enemy',2)):
  f=f'{w}-{t}-lane{l}-007-flow.webp'
  o,p=[Image.open(q/f).convert('RGB') for q in (base,new)]
  assert ImageChops.difference(o,p).getbbox(),f
  image=Image.new('RGB',(o.width,o.height*2+40),(25,29,36))
  draw=ImageDraw.Draw(image)
  draw.text((9,3),'MEVCUT YURUYUS',fill='white');draw.text((9,o.height+23),'DESTEK NOKTASI DENEYI',fill='white')
  image.paste(o,(0,20));image.paste(p,(0,o.height+40));image.save(out/f,quality=88)
(out/'projected-floor.json').write_text(json.dumps(result,indent=2))
print('12/12 reduced held-frame projected floor displacement; no physical or anatomically tracked paw claim')
