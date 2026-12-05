from pathlib import Path
import json,sys
def load(p):return json.loads((Path(p)/'results.json').read_text())
a,b=map(load,sys.argv[1:])
assert len(a)==len(b)==8
out=[]
for x,y in zip(a,b):
    assert x==y,x['label']
    t=x['trace']
    hits=t[-1]['hits'];active=[r for r in t if r['buried']]
    assert hits and all(h['actorX']==hits[0]['actorX'] for h in hits)
    assert active and all(not r['hittable'] for r in active)
    assert not any(r['errors'] for r in t) and not x['errors']
    out.append(dict(case=x['label'],ticks=len(t),buried_ticks=len(active),damage=[h['before']-h['after'] for h in hits],trail_draws=sum(len(r['trail']) for r in t)))
print(json.dumps(dict(pairs=len(out),paired_ticks=sum(r['ticks'] for r in out),cases=out),indent=2))
