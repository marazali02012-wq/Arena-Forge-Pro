from pathlib import Path
import json,sys
def load(p):return json.loads((Path(p)/'results.json').read_text())
a,b=map(load,sys.argv[1:]); assert len(a)==len(b)==16
out=[]
for x,y in zip(a,b):
 assert (x['label'],x['init'],x['errors'])==(y['label'],y['init'],y['errors'])
 assert len(x['trace'])==len(y['trace'])
 ally='-ally-' in x['label'];rows=[]
 for l,r in zip(x['trace'],y['trace']):
  lt,rt=l['trail'],r['trail']
  assert {k:v for k,v in l.items() if k!='trail'}=={k:v for k,v in r.items() if k!='trail'},(x['label'],l['t'])
  if rt:
   assert len(rt)==len(lt)==1 and rt[0]['art']=='ridge' and lt[0]['art']=='legacy'
   assert rt[0]['frame']==lt[0]['frame'] and rt[0]['y']==lt[0]['y']
   assert abs(rt[0]['x']-lt[0]['x'])<5
   assert r['buried'] and not r['hittable']
  elif ally: assert not lt
  if not ally: assert not rt and not lt
  if rt:rows+=rt
 assert len(rows)==0 if not ally else len(rows)>=15
 hits=x['trace'][-1]['hits']
 out.append(dict(case=x['label'],ticks=len(x['trace']),buried=sum(z['buried'] for z in x['trace']),damage=[h['before']-h['after'] for h in hits],artDraws=len(rows),frames=sorted({f['frame'] for f in rows})))
print(json.dumps(dict(pairs=len(out),paired_ticks=sum(r['ticks'] for r in out),cases=out),indent=2))
