from pathlib import Path
import json,sys
def read(p):return json.loads((Path(p)/'results.json').read_text())
a,b=map(read,sys.argv[1:]);assert len(a)==len(b)==8
result=[]
for x,y in zip(a,b):
    assert x==y,x['label']
    t=x['trace'];hit=t[-1]['hits'];air=[r for r in t if r['air']]
    assert len(hit)==1 and hit[0]['before']-hit[0]['after']==28
    assert len(air)==15 and all(not r['hittable'] for r in air)
    assert len({j['frame'] for r in t for j in r['atlasFrames']})==12
    assert not any(r['errors'] for r in t) and not x['errors']
    result.append({'case':x['label'],'ticks':len(t),'air_ticks':len(air),'actual_damage':28,'atlas_frames':12})
print(json.dumps(dict(pairs=len(result),paired_ticks=sum(r['ticks'] for r in result),cases=result),indent=2))
