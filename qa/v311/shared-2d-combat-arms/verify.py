import collections
import json
import math
from pathlib import Path
def read(p):
    return json.loads(Path(p).read_text())
a,b=(read(f'heroic-{t}/result.json') for t in ('shared-before','shared-v2'))
new='b2e1d6bebb957fe5f8e12a13e0d17bbac70e5294d08fbf913bed03ef11b8b28a'
assert b['hash']==new and a['hash']=='283cd7a6f78086f35f90f91b1a658ed34ae29789a4039ff1db6ebb86e5198adc'
assert not a['errors'] and not b['errors'] and len(a['cases'])==len(b['cases'])==14
live={}
for x,y in zip(a['cases'],b['cases']):
    assert all(x[k]==y[k] for k in ('team','lane','type','setup','min','hits'))
    assert all(not f['drawErrors'] and not f['errors'] for f in y['trace'])
    assert x['hits']>0
    for i,j in zip(x['trace'],y['trace']):
        assert all(i[k]==j[k] for k in ('aHp','bHp','hits','eng','dist','x','tau'))
        assert not (i['grip'] or {}).get('parts')
        if (j['grip'] or {}).get('parts'):
            assert j['tau'] is not None and not j['stunned']
    painted=sum(bool((f['grip'] or {}).get('parts')) for f in y['trace'])
    assert painted>0 and max((f['grip'] or {}).get('parts',0) for f in y['trace'])<=4
    live.setdefault(y['type'],{})[y['team']]=painted
m=read('matrix-final.json')
assert m['hash']==new and len({x['id'] for x in m['output']})==59
classes=collections.Counter(x['status'] for x in m['output'])
assert classes=={'articulated':35,'atlas-animated':23,'spear-pilot':1}
full={}
for mode in ('arena','tower','echo'):
    d=read(f'shared-full/51150/{mode}.json')
    assert d['sha']==new and len(d['tally'])==1 and not d['errors'] and not d['summary']['errors'] and not d['summary']['playing']
    full[mode]={'done':True,'won':d['tally'][0]['result']}
cold=sorted(x['cold'] for x in m['output'] if 'cold' in x and x['status']=='articulated')
warm=sorted(w for x in m['output'] if x['status']=='articulated' for w in x['warm'])
def q(v):return {k:round(v[min(len(v)-1,math.ceil(r*len(v))-1)],2) for k,r in [('p50',.5),('p95',.95),('max',1)]}
print(json.dumps({'battle':live,'matrix':classes,'full_matches':full,'draw_timer_ms_host':{'cold':q(cold),'warm':q(warm)}},indent=2))
