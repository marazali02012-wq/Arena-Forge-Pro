from pathlib import Path
import sys,json
def read(p):return json.loads((Path(p)/'results.json').read_text())
a,b,c=map(read,sys.argv[1:]);assert len(a)==len(b)==9 and len(c)==1
def state(t):
    return {k:v for k,v in t.items() if k not in ('impact','wind')}
assert [state(t) for t in a[0]['trace']]==[state(t) for t in c[0]['trace']]
assert [t['impact'] for t in a[0]['trace']]==[t['impact'] for t in c[0]['trace']]
assert not any(t['wind'] for t in c[0]['trace'])
o=[]
for x,y in zip(a,b):
    assert len(x['trace'])==len(y['trace'])==61
    assert x['init']==y['init']
    m=x['mode']
    tx,ty=x['trace'],y['trace']
    assert [state(t) for t in tx]==[state(t) for t in ty],m
    assert not any(t['errors'] for t in ty),m
    old=[im for t in tx for im in t['impact']];wind=[im for t in ty for im in t['wind']]
    assert not any(t['impact'] for t in ty)
    f=ty[-1]['hits']
    actual=[(h['uid'],h['before']-h['after']) for h in f]
    if m in ('normal','kill','shield'):
        assert old and wind and len(f)==2,m
        assert len({p[0] for p in wind})==1
        assert set(p[3] for p in wind)=={1 if x['team']=='ally' else -1}
        assert sorted({int(i[-1]) for t in ty for i in t['flight']})==list(range(12))
        touched=next(t for t in ty if t['hits'])
        assert (touched['actor'][1]-touched['targets'][0][1])*(1 if x['team']=='ally' else -1)>0
        assert all(t['hits'] for t in ty if t['wind'])
        assert [d for uid,d in actual]==[1 if m=='kill' else 0 if m=='shield' else 18,11]
    else:
        assert not old and not wind
        if m in ('cancel','escape'):assert not f
    o.append(dict(mode=m,team=x['team'],width=x['w'],lane=x['lane'],hits=actual,legacy_ice_draws=len(old),wind_draws=len(wind)))
print(json.dumps(dict(pairs=len(o),paired_ticks=61*len(o),corrupt_exact=61,cases=o),indent=2))
