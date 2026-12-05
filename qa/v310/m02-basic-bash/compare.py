import json
from pathlib import Path
a,b=[json.loads(Path(q,'results.json').read_text())['results'] for q in ('old','new')]
assert len(a)==len(b)==8
out=[]
for x,y in zip(a,b,strict=True):
    assert {k:v for k,v in x.items() if k!='trace'}=={k:v for k,v in y.items() if k!='trace'}
    a0,b0=x['trace'],y['trace']
    slim=lambda t:{k:v for k,v in t.items() if k not in ('basic','shared')}
    assert list(map(slim,a0))==list(map(slim,b0)) and len(a0)==64
    assert all(not r['errors'] for r in b0)
    hits=[o for o in b0[-1]['actorHits'] if o['before']>o['after']]
    older=[t for t in a0 if t['shared']]
    newer=[t for t in b0 if t['basic']]
    mode=x['mode']
    if mode in ('normal','kill'):
        assert hits and older and newer and not any(t['shared'] for t in b0),(mode,x['team'],x['lane'])
        assert abs(older[0]['t']-hits[0]['t'])<1e-6 and abs(newer[0]['t']-hits[0]['t'])<1e-6
        assert all(0<=q['frame']<8 and q['px']<=35 and q['dir']==(1 if x['team']=='ally' else -1) for row in newer for q in row['basic'])
        assert all(any(-1e-8<=t['t']-h['t']<=.211 for h in hits) for t in newer)
        if mode=='kill':assert hits[0]['after']==0 and any(t['fallen'] for t in b0)
    else:
        assert not newer and [t['shared'] for t in a0]==[t['shared'] for t in b0]
        if mode=='other':assert older and hits
        if mode=='shield':assert not older and not hits
        if mode=='ability':assert [v['before']-v['after'] for v in b0[-1]['hits']]==[14]*3 and any(t['solid'] for t in b0)
    out.append(dict(case=[x[k] for k in ('team','width','lane','mode')],steps=64,oldFrames=len(older),newFrames=len(newer),basicDamage=[h['before']-h['after'] for h in hits],sameMechanics=True,
      ultimateFrames=sum(bool(r['solid']) for r in b0),fallenPeak=max(r['fallen'] for r in b0)))
bad=json.loads(Path('bad','results.json').read_text())['results']
assert bad[0]==a[0]
print(json.dumps(dict(cases=out,fallbackExact=True),indent=2))
