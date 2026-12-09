from pathlib import Path
import json,sys
a,b=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
assert len(a['runs'])==len(b['runs'])==2
out=[]
for x,y in zip(a['runs'],b['runs']):
 assert (x['w'],x['team'])==(y['w'],y['team'])
 assert not any(z['errors'] or z['fx_errors'] for z in (x,y))
 for id,post in y['real'].items():
  pre=x['real'][id];assert len(pre)==len(post)==120
  assert [{k:v for k,v in f.items() if k!='paint'} for f in pre]==[{k:v for k,v in f.items() if k!='paint'} for f in post],(y['w'],id)
  counts={}
  for r in post:
   for f,n in r['paint']:counts[f]=counts.get(f,0)+n
  assert counts and not any(r['paint'] for r in pre),(y['w'],id)
  out.append(dict(width=y['w'],team=y['team'],id=id,ticks=len(post),draws=counts))
print(json.dumps(dict(base=a['sha'],candidate=b['sha'],cases=len(out),paired_ticks=sum(x['ticks'] for x in out),results=out),indent=2))
