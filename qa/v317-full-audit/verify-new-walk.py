from pathlib import Path
import json,statistics,sys
old,new=map(Path,sys.argv[1:3])
a,b=(json.loads((p/'gait.json').read_text()) for p in (old,new))
def get(m):
 series=m['trace']
 phases=[(v['p']-u['p'])%1 for u,v in zip(series,series[1:])]
 steps_per_sec=2*sum(phases)/(series[-1]['t']-series[0]['t'])
 errs=[];dx=[]
 for side in range(2):
  for j,v in enumerate(series):
   q=(v['p']+.5*side)%1
   if v['walk']>.97 and q<v['sf']:
    err=v['soles'][side]-v['vis']['y'];errs.append(err)
    if j:
     u=series[j-1]
     if u['walk']>.97 and (u['p']+side*.5)%1<q:
      dx.append(abs(v['feet'][side][0]-u['feet'][side][0]))
 assert len(errs)>=70 and len(dx)>50
 return {'steps_per_sec':steps_per_sec,'sole_abs_mean':statistics.mean(abs(e) for e in errs),'deepest_screen_px':max(errs),'most_above_screen_px':min(errs),'ankle_horizontal_p99':sorted(dx)[int(len(dx)*.99)-1],'contact_samples':len(errs)}
out=[]
for v,w in zip(a,b):
 assert (v['w'],v['team'],v['lane'])==(w['w'],w['team'],w['lane'])
 assert len(v['trace'])==len(w['trace'])==91
 for i,(l,r) in enumerate(zip(v['trace'],w['trace'])):
  assert all(l[k]==r[k] for k in ('t','hp','enemyHp','x','enemyX','facing','hits','kind')),i
 p,q=get(v),get(w)
 out.append(dict(width=v['w'],team=v['team'],old=p,new=q))
print(json.dumps(out,indent=2))
