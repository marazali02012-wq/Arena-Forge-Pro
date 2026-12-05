import json,statistics,sys,math
from pathlib import Path
a=json.loads(Path(sys.argv[1],'results.json').read_text())
o=[]
for z in a:
 r=z['trace'];n=[];end=[];early=[];body=[];stance=0
 for i,(x,y) in enumerate(zip(r,r[1:])):
  if x['soil'] is None or y['soil'] is None:continue
  mx=abs(y['laneX']-x['laneX']);body.append(mx)
  if mx<.2 or x['draw']['attack'] is not None or y['draw']['attack'] is not None or x['draw']['eng'] or y['draw']['eng']:continue
  for j in range(2):
   q=(x['phaseWalk']+.5*j)%1;p=(y['phaseWalk']+.5*j)%1
   if .025<q<p<min(x['sf'],y['sf'])-.025:
    stance+=1
    d=abs(y['soil'][j][0]-x['soil'][j][0])
    if y['weight']>=.90 and x['weight']>=.90:n.append(d)
    elif i<18:early.append(d)
    else:end.append(d)
 o.append(dict(card=z['card'],team=z['team'],lane=z['lane'],steps=len(r),ground_pairs=stance,stable=len(n),med=round(statistics.median(n),3) if n else None,stable_max=round(max(n),3) if n else None,early_max=round(max(early),3) if early else None,end_max=round(max(end),3) if end else None,hits=r[-1]['draw']['hits'],errors=sum(x['errors'] for x in r)))
print(json.dumps(o,indent=1))
