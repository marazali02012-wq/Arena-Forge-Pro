import json
from pathlib import Path
old,new,bad=[json.loads(Path(d,'results.json').read_text())['results'] for d in ('old','final','bad-final')]
assert len(old)==len(new)==7 and bad[0]==old[0]
def same(r):return {k:v for k,v in r.items() if k not in ('solid','impacts','oldImpacts')}
result=[]
for ob,ne in zip(old,new,strict=True):
    a,b=ob['trace'],ne['trace']
    assert {k:v for k,v in ob.items() if k!='trace'}=={k:v for k,v in ne.items() if k!='trace'}
    assert list(map(same,a))==list(map(same,b)) and len(a)==130 and all(not s['errors'] for s in b)
    before=[r for r in a if r['impacts']]
    after=[r for r in b if r['solid']]
    assert all(not r['oldImpacts'] for r in b)
    if ne['mode']=='cancel':
        assert not before and not after and all(not r['hits'] for r in b)
    else:
        assert before and after and not any(r['impacts'] for r in b)
        event=after[0]['sheet'][0]
        assert abs(after[0]['t']-event[0])<1e-7 and event[1]==.9
        assert all(q['dir']==(1 if ne['team']=='ally' else -1) and 0<=q['frame']<8 for row in after for q in row['solid'])
        assert max(q['h'] for r in after for q in r['solid'])<=19.0
        assert after[-1]['t']-after[0]['t']<=.361
        if ne['mode']=='normal':
            hits=[v['before']-v['after'] for v in b[35]['hits']]
            assert hits==[14,14,14]
        if ne['mode']=='shield':
            assert b[-1]['hits'][0]['after']==b[-1]['hits'][0]['before']
        if ne['mode']=='kill':
            assert b[-1]['hits'][0]['after']==0 and any(r['fallen'] for r in b)
        assert any(r['wards'] for r in b)
    result.append(dict(case=[ne[k] for k in ('team','width','lane','mode')],steps=len(a),
        oldFrames=len(before),groundFrames=len(after),hits=[v['before']-v['after'] for v in b[-1]['hits']],
        gravestoneCount=max(r['fallen'] for r in b),height=round(max((q['h'] for t in after for q in t['solid']),default=0),2),sameMechanics=True))
print(json.dumps(dict(fallbackExact=True,cases=result),indent=2))
