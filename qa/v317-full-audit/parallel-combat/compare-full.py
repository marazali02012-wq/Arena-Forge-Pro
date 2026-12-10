# G01 visual cap and G02 invariants on exact, paired controlled scenarios.
from pathlib import Path
import json,sys
dirs=[Path(a) for a in sys.argv[1:4]]
v320,candidate,v319=(json.loads((d/'trace.json').read_text()) for d in dirs)
keys=v320['rows'].keys()
assert keys==candidate['rows'].keys()==v319['rows'].keys() and len(keys)==12
def logic(r):
 return [r['ts'],r['gameRng'],r['portal'],*[[u[k] for k in ('hp','x','team','dir','phase','hit','hitAt')] for u in (r['a'],r['b'])]]
def measure(seq):
 keep=[r for r in seq if r['a']['head'] and r['b']['head'] and r['a']['lungeX'] and r['b']['lungeX'] and not r['a']['phase'] and not r['b']['phase'] and r['a']['hit'] and abs(r['a']['hitAt']-r['b']['hitAt'])<.05]
 assert len(keep)>=6
 return len(keep),round(min(abs(r['a']['head'][0]-r['b']['head'][0]) for r in keep),3),min(keep[0]['a']['vis'][2],keep[0]['b']['vis'][2])
report={'sha':[v320['sha'],candidate['sha'],v319['sha']],'cases':{},'gameplay_rows':0,'older_v319_v320_gameplay_rows':0,'math_random':{},'candidate_source':str(dirs[1])}
for k in keys:
 a,b,c=(v['rows'][k] for v in (v320,candidate,v319))
 assert len(a)==len(b)==len(c)==110
 assert [logic(r) for r in a]==[logic(r) for r in b], (k,'candidate mechanics drift')
 g02_same=[logic(r) for r in a]==[logic(r) for r in c]
 if g02_same: report['older_v319_v320_gameplay_rows']+=len(a)
 else:
  report.setdefault('older_v319_v320_mismatches',{})[k]=[i for i,(x,z) in enumerate(zip(a,c)) if logic(x)!=logic(z)]
 n0,d0,scale=measure(a);n1,d1,_=measure(b)
 assert d1-d0>=scale*.1,(k,n0,n1,d0,d1,scale)
 report['gameplay_rows']+=len(a)
 report['cases'][k]={'before_px':d0,'after_px':d1,'scannable':(n0,n1),'delta_px':round(d1-d0,3),'damage_each_side':[round(3000-a[-1][t]['hp'],2) for t in ('a','b')]}
 report['math_random'][k]={}
 for tag,z in [('candidate',b),('v319',c)]:
  diff=[(i,x['mathRng'],y['mathRng'],x['randomSources'],y['randomSources']) for i,(x,y) in enumerate(zip(a,z)) if (x['mathRng'],x['rngCalls'])!=(y['mathRng'],y['rngCalls'])]
  keys2={k for _,_,_,x,y in diff for k in x.keys()|y.keys() if x.get(k)!=y.get(k)}
  report['math_random'][k][tag]={'mismatched_rows':len(diff),'different_callers':sorted(keys2)}
print(json.dumps(report,ensure_ascii=False,indent=2))
