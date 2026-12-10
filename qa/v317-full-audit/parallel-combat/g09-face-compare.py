#!/usr/bin/env python3
from pathlib import Path
import json, collections,sys
def read(name):return json.loads(Path(name,'trace.json').read_text())
a,b=map(read,sys.argv[1:3])
for k,r0 in a['rows'].items():
 r1=b['rows'][k];n0=sum(len(r['cross']) for r in r0);n1=sum(len(r['cross']) for r in r1)
 step0=sum(bool(r['cross']) for r in r0); step1=sum(bool(r['cross']) for r in r1)
 p0=sum(len(r['paint']) for r in r0);p1=sum(len(r['paint']) for r in r1)
 shifts=collections.Counter();moved=0;clipped=0;overlap=0;countdif=0;maxdelta=0
 for u,v in zip(r0,r1,strict=True):
  # The sampled raw Math.random stream also includes wall-clock particles/audio. Keep the
  # deterministic engine RNG and all HP/target/event state strict; only documented cosmetic call sites may differ.
  skip={'paint','cross','mathRng','rngCalls','randomSources'}
  assert {k:a for k,a in u.items() if k not in skip}=={k:a for k,a in v.items() if k not in skip}
  rs0,rs1=u['randomSources'],v['randomSources']
  different={key for key in rs0.keys()|rs1.keys() if rs0.get(key,0)!=rs1.get(key,0)}
  assert different<={'at af222Ok','at rnd','at smp'},(k,different)
  if [p['t'] for p in u['paint']]!=[p['t'] for p in v['paint']]:countdif+=1
  assert [(p['t'],p['alpha'],p['y']) for p in u['paint']]==[(p['t'],p['alpha'],p['y']) for p in v['paint']]
  for i,p in enumerate(v['paint']):
   l,t,r,bt=p['rect']
   if not (l>=0 and r<=int(k[:3]) and t>=0 and bt<=360):clipped+=1
   d=u['paint'][i] if i<len(u['paint']) else p
   if p['t']==d['t'] and (p['x'],p['y'])!=(d['x'],d['y']):
    moved+=1;maxdelta=max(maxdelta,abs(p['x']-d['x']),abs(p['y']-d['y']))
   for q in v['paint'][i+1:]:
    ll,tt,rr,bb=q['rect']
    if max(ll,l)<min(rr,r) and max(tt,t)<min(bb,bt):overlap+=1
 print(k,dict(n0=n0,n1=n1,step0=step0,step1=step1,paintsBefore=p0,paintsAfter=p1,paintCountDifFrame=countdif,moved=moved,maxDeltaPx=maxdelta,clipped=clipped,labelOverlap=overlap))
