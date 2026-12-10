from pathlib import Path
import json,sys
old,new=map(Path,sys.argv[1:3]);goal=sys.argv[3]
a,b=(json.loads((x/'trace.json').read_text()) for x in (old,new))
assert a['rows'].keys()==b['rows'].keys()
def logic(r):
 return [r['ts'],r['gameRng'],r['mathRng'],r['rngCalls'],r['portal'],*[[u[k] for k in ('hp','x','team','dir','phase','hit','hitAt')] for u in (r['a'],r['b'])]]
out={}
for k,frames in b['rows'].items():
 before=a['rows'][k];assert len(before)==len(frames)
 assert [logic(r) for r in before]==[logic(r) for r in frames],(k,'mechanical or RNG drift')
 def measure(seq):
  keep=[r for r in seq if r['a']['head'] and r['b']['head'] and r['a']['lungeX'] and r['b']['lungeX'] and not r['a']['phase'] and not r['b']['phase'] and r['a']['hit'] and abs(r['a']['hitAt']-r['b']['hitAt'])<.05]
  assert len(keep)>=6,k
  scale=min(keep[0]['a']['vis'][2],keep[0]['b']['vis'][2])
  return {'count':len(keep),'min_css':round(min(abs(r['a']['head'][0]-r['b']['head'][0]) for r in keep),2),'scale':round(scale,2)}
 x,y=measure(before),measure(frames)
 out[k]={'before':x,'after':y,'delta_css':round(y['min_css']-x['min_css'],2),'hp_delta_ally':round(3000-frames[-1]['a']['hp'],2),'hp_delta_opp':round(3000-frames[-1]['b']['hp'],2)}
print(json.dumps(out,indent=2))
assert all(m['delta_css']>=m['before']['scale']*.10 for m in out.values()),'G01: opposed normal strike did not increase head separation'
