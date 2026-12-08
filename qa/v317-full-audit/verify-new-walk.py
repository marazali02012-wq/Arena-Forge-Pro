from pathlib import Path
import json,statistics,sys,math
old,new=map(Path,sys.argv[1:3])
a,b=(json.loads((p/'gait.json').read_text()) for p in (old,new))
expected=[(740,'ally',1),(800,'enemy',1)]
for dataset in (a,b):
 assert isinstance(dataset,list) and len(dataset)==len(expected),'Missing or extra scenarios'
 assert [(v['w'],v['team'],v['lane']) for v in dataset]==expected,'Unexpected scenario coverage/order'
 assert all(len(v['trace'])==91 for v in dataset),'Incomplete trace'
def get(m):
 series=m['trace']
 for v in series:
  assert all(math.isfinite(v[k]) for k in ('p','sf','t','walk')),'Nonfinite gait state'
  assert all(math.isfinite(y) for y in v['soles']) and math.isfinite(v['vis']['y']),'Nonfinite foot contact'
  assert len(v['soles'])==len(v['feet'])==2 and all(len(f)==2 and all(math.isfinite(c) for c in f) for f in v['feet']),'Invalid foot samples'
 assert all(v['t']>u['t'] for u,v in zip(series,series[1:])),'Non-increasing timestamps'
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
# Optional gate: a lower mean must not hide an extreme contact regression.
# 0.01 CSS px is a numerical tolerance, not visual acceptance.
if '--strict' in sys.argv[3:]:
 regressions=[]
 for row in out:
  p,q=row['old'],row['new']
  for key,direction in [('sole_abs_mean',1),('deepest_screen_px',1),('most_above_screen_px',-1),('ankle_horizontal_p99',1)]:
   before,after=direction*p[key],direction*q[key]
   if key in ('deepest_screen_px','most_above_screen_px'): before,after=max(0,before),max(0,after)
   if after-before>0.01:
    regressions.append(f"{row['width']} {row['team']} {key}: {p[key]:.4f} -> {q[key]:.4f}")
 if regressions: sys.exit('RED: '+ '; '.join(regressions))
