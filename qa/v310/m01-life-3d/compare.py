import json
from pathlib import Path
from collections import Counter
read=lambda d:json.loads(Path(d,'results.json').read_text())
a,b=read('old'),read('new')
assert len(a)==len(b) and len(a) in (4,5)
# Also supports split harness runs for the unrelated-card scenario.
if len(a)==4:a+=read('old-other')
if len(b)==4:b+=read('new-other')
assert len(a)==len(b)==5
rep=[]
for x,y in zip(a,b,strict=True):
    assert x['label']==y['label'] and x['errors']==y['errors']==[]
    assert {k:v for k,v in x['init'].items() if k!='initialPaint'}=={k:v for k,v in y['init'].items() if k!='initialPaint'}
    st=lambda r:{k:v for k,v in r.items() if k!='visuals'}
    assert list(map(st,x['trace']))==list(map(st,y['trace']))
    assert not any(r['errors'] for r in x['trace'])
    old=Counter(p['kind'] for r in x['trace'] for p in r['visuals'])
    new=Counter(p['kind'] for r in y['trace'] for p in r['visuals'])
    if 'kilicli' in x['label']:
        assert len(y['init']['initialPaint'])==4
        assert all(p['kind']=='new-entry' for p in y['init']['initialPaint'])
        assert all(p['kind'].startswith('summon_circle') for p in x['init']['initialPaint'])
        assert old['death_dissolve']>0 and new['new-death']>0 and new['new-death']<old['death_dissolve']
        assert set(new)=={'new-entry','new-death'}
        rfirst=next(r for r in y['trace'] if any(p['kind']=='new-death' for p in r['visuals']))
        assert rfirst['living']==1 and rfirst['fallen'] and len(rfirst['hits'])==1
        assert len(y['trace'][-1]['hits'])==2
        assert y['trace'][-1]['fallen']==y['trace'][-1]['visuals']==[]
    else:
        assert old==new and not any(v.startswith('new-') for v in new) and any(k.startswith('death_dissolve') for k in new)
        assert x['trace']==y['trace']
    rep.append(dict(case=x['label'],ticks=len(y['trace']),unchanged=True,old=old,new=new,hitCount=len(y['trace'][-1]['hits']),
                 fallenTicks=sum(bool(r['fallen']) for r in y['trace'])))
assert read('bad')[0]==a[0]
print(json.dumps(dict(cases=rep,malformedAtlasesExactStockFallback=True),indent=2))
