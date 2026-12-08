#!/usr/bin/env python3
"""Attribute DevTools CPU samples to browser long-task windows with alignment boundaries."""
import json,sys
from collections import Counter
from pathlib import Path
p=Path(sys.argv[1])
out={'source':json.loads((p.parent/'run'/'source.json').read_text()),'rows':[]}
def top(c,n=8):return [dict(name=k,samples=v) for k,v in c.most_common(n)]
for w in (list(map(int,sys.argv[2:])) or [740,800]):
 q=json.loads((p/f'{w}.json').read_text())
 prof=json.loads((p/f'{w}.cpuprofile').read_text())
 nodes={n['id']:n for n in prof['nodes']}
 parent={ch:n['id'] for n in nodes.values() for ch in n.get('children',[])}
 def name(k):
  f=nodes[k]['callFrame'];return f['functionName'] or ('(anonymous):'+str(f['lineNumber']+1))
 def stack(k):
  r=[name(k)]
  while k in parent:k=parent[k];r.append(name(k))
  return r
 acc=0; samples=[]
 for d,k in zip(prof['timeDeltas'],prof['samples']):
  acc+=d;samples.append((acc/1000.,k))
 lo=q['profileBefore']; hi=q['steadyStart']; offset=(lo+hi)/2
 longtasks=[(t,l) for t,l in q['long'] if t>=hi and t+l<=q['end']]
 def match(off):return [(t,l,[k for ms,k in samples if t<=ms+off<t+l]) for t,l in longtasks]
 window=match(offset)
 leaf=Counter(name(k) for t,l,ks in window for k in ks)
 ranks=Counter(s for t,l,ks in window for k in ks for s in set(stack(k)))
 significant=[]
 for t,l,ks in sorted(window,key=lambda v:-v[1])[:10]:
  significant.append({'after_click_ms':round(t-q['click'],1),'duration_ms':l,'sample_count':len(ks),
   'leaf':top(Counter(name(k) for k in ks),6),'inclusive':top(Counter(s for k in ks for s in set(stack(k)) if s!='(root)'),10)})
 lean=lambda o:top(Counter(name(k) for _,_,ks in match(o) for k in ks))
 print(w,'align_ms',round(hi-lo,2),'long',len(window),'leaf',top(leaf),file=sys.stderr)
 out['rows'].append({'width':w,'units_peak':q['peak_units'],'drags':q['drags'],'profile_offset_uncertainty_ms':round(hi-lo,3),'long_task_count':len(window),
 'leaf':top(leaf,24),'inclusive':top(ranks,24),'begin_bound_leaf':lean(lo),'end_bound_leaf':lean(hi),'significant':significant})
print(json.dumps(out,indent=2))
