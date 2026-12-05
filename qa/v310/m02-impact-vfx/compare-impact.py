import json,math
from pathlib import Path
B,C=[json.loads(Path(x,'results.json').read_text()) for x in ('prev','next')]
keys='t phase ward event hits actor ally targets other fallen errors sheet rings wards'.split()
def gameplay(x):return tuple(x[k] for k in keys)
out=[]
for x,y in zip(B['results'],C['results']):
 a,b=x['trace'],y['trace'];assert x['team']==y['team']
 assert list(map(gameplay,a))==list(map(gameplay,b))
 i=next(i for i,t in enumerate(b) if t['event'] and t['hits'])
 time=b[i]['event']['t']
 assert math.isclose(time,b[i]['sheet'][0][0],abs_tol=1e-7)
 draws=[t for t in b if t['impacts']]
 old=[t for t in a if t['oldImpacts']]
 assert old and draws and all(not t['oldImpacts'] for t in b)
 assert abs(draws[0]['t']-time)<.05 and all(t['t']>=time and t['t']-time<.42 for t in draws)
 assert all(x['dir']==(1 if y['team']=='ally' else -1) for t in draws for x in t['impacts'])
 h=max(v['h'] for t in draws for v in t['impacts'])
 H=max(v['h'] for t in old for v in t['oldImpacts'])
 assert h<H*.30
 out.append(dict(team=y['team'],t0=time,unchanged=True,newHeight=h,oldHeight=H,newLast=draws[-1]['t']-time,oldLast=old[-1]['t']-time,lastFrameAge=draws[-1]['t']-time,events=b[i]['sheet'],hits=b[i]['hits']))
assert gameplay(B['flagged'])==gameplay(C['flagged'])
assert gameplay(B['consumed'])==gameplay(C['consumed'])
Path('verified-impact.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
