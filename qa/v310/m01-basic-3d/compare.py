import json,sys
from pathlib import Path
a=json.loads((Path(sys.argv[1])/'results.json').read_text())['base']
b=json.loads((Path(sys.argv[2])/'results.json').read_text())['candidate']
assert len(a)==len(b)==6
result=[]
for x,y in zip(a,b,strict=True):
    assert x['label']==y['label'] and x['init']==y['init'] and x['errors']==y['errors']==[]
    old,new=x['trace'],y['trace']
    slim=lambda r:{k:v for k,v in r.items() if k not in ('basic','original')}
    # Prior dual-contact atlas paints and poses must stay bit-for-bit in trace.
    assert [slim(r) for r in old]==[slim(r) for r in new],x['label']
    nOld=sum(len(z['original']) for z in old);nNew=sum(len(z['original']) for z in new)
    nArt=sum(len(z['basic']) for z in new)
    assert not any(z['basic'] for z in old)
    hits=[h for h in new[-1]['hits'] if h['kind']=='basic' and h['after']<h['before']]
    if x['label'].endswith('-normal'):
        T=hits[0]['time']
        window=lambda r:T-1e-8<=r['t']<T+.19
        assert any(z['original'] for z in old if window(z)),x['label']+' old art not traced'
        assert not any(z['original'] for z in new if window(z)),x['label']+' old white atlas still active'
        assert next(z for z in new if z['basic'])['t']==T,x['label']+' delayed'
        assert sum(len(z['basic']) for z in new if window(z))>=4
        for r in new:
            for q in r['basic']:
                assert 0<=q['frame']<8 and q['px']<=38 and q['alpha']>0
                assert q['dir']==(-1 if '-enemy-' in x['label'] else 1)
                assert any(-1e-8<=r['t']-h['time']<=.205 for h in hits)
    else:
        assert nArt==0 and [z['original'] for z in old]==[z['original'] for z in new]
    result.append(dict(case=x['label'],steps=len(new),hitDamage=[i['before']-i['after'] for i in hits],oldSharedDraws=nOld,newSharedDraws=nNew,steelDraws=nArt,
                       previousDualStrikeDraws=sum(len(r['paint']) for r in new)))
print(json.dumps(result,indent=2))
