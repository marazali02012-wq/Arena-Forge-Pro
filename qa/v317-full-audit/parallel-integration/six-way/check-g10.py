from pathlib import Path
import sys,json
def read(x):
 return json.loads((Path(x)/'trace.json').read_text())
A,B=map(read,sys.argv[1:])
assert A['sha']=='866ca6b6d535eb203047b46f1b79b0dc05895fbb500a4e681e266f16ff51f249' and B['sha']=='0be1f941d3a0b38c77e9f0865f9e782530087061f9527f5baeee6029da8e2bd4'
assert A['rows'].keys()==B['rows'].keys() and len(A['rows'])==8
out={}
for k,x in A['rows'].items():
 y=B['rows'][k];assert len(x)==len(y)==80
 assert all(all(p[t]==q[t] for t in ('ts','state','portal','fallen','gameRng')) for p,q in zip(x,y)),k
 g=[(i,v) for i,t in enumerate(x) for v in t['gold']];h=[(i,v) for i,t in enumerate(y) for v in t['gold']]
 if k.endswith('-lethal'):
  assert [r['draws'] for r in x]==[r['draws'] for r in y] and g==h
 else:
  assert g and len(g)==len(h)
  for (i,v),(j,w) in zip(g,h):
   assert i==j and all(v[t]==w[t] for t in ('phase','x','y','r')) and v['alpha']==1 and 0<w['alpha']<=.43 and abs(w['alpha']-.43*(1-w['phase']/.35))<1e-9
  dome=lambda rs:[(i,v) for i,t in enumerate(rs) for v in t['draws'] if v['active'][:2]==['dome',701]]
  assert dome(x) and dome(x)==dome(y)
 out[k]={'ticks':len(x),'burstCalls':len(g),'peakAlphaBefore':max((v['alpha'] for _,v in g),default=None),'peakAlphaAfter':max((v['alpha'] for _,v in h),default=None)}
print(json.dumps({'base':A['sha'],'candidate':B['sha'],'cases':out},indent=2))
