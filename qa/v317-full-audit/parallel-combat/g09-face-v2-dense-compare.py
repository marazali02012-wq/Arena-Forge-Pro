#!/usr/bin/env python3
import json,sys,collections
from pathlib import Path
a,b=(json.loads(Path(p,'trace.json').read_text()) for p in sys.argv[1:3])
assert tuple(a['rows'])==tuple(b['rows'])==('800-ally-2',)
x,y=list(a['rows'].values())[0],list(b['rows'].values())[0]
assert len(x)==len(y) and len(x)>=130
assert all(w['units']==18 for w in x+y)
assert all(abs(q['ts']-p['ts']-.016)<1e-7 for p,q in zip(x,x[1:]))
present=lambda t:[(q['layout'],q['t'],q['alpha'],q['y']) for q in t['paint']]
assert all(present(p)==present(q) and all(g[0] is not None for g in present(p)) for p,q in zip(x,y,strict=True))
with_occlusion=lambda seq:{(i,d['uid'],d['num']) for i,f in enumerate(seq) for d in f['cross']}
old,now=with_occlusion(x),with_occlusion(y)
clipped=lambda p:sum(d['rect'][0]<0 or d['rect'][1]<0 or d['rect'][2]>800 or d['rect'][3]>360 for d in p['paint'])
def overlaps(seq):
 for i,f in enumerate(seq):
  v=f['paint']
  for j,d in enumerate(v):
   l,t,r,bt=d['rect']
   for q in v[j+1:]:
    ll,tt,rr,bb=q['rect']
    if max(ll,l)<min(rr,r) and max(tt,t)<min(bb,bt):yield (i,d['layout']['id'],q['layout']['id'])
m0,m1=set(overlaps(x)),set(overlaps(y)); c0,c1=sum(map(clipped,x)),sum(map(clipped,y))
print(dict(stock=a['sha'],candidate=b['sha'],steps=len(x),actors=18,peakQueue=max(w['queue'] for w in x),glyphs=sum(len(present(w)) for w in x),headsBefore=len(old),headsAfter=len(now),newHeadCases=len(now-old),overlapBefore=len(m0),overlapAfter=len(m1),newOverlap=list(m1-m0)[:10],clipBefore=c0,clipAfter=c1))
assert not m1-m0 and c1<=c0 and len(now)<len(old)
