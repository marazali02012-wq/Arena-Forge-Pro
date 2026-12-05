import json
from pathlib import Path
old,new,bad=[json.loads(Path(q,'results.json').read_text()) for q in ('old','new','bad')]
assert len(old)==len(new)==6 and len(bad)==1
assert old[0]==bad[0]
out=[]
for x,y in zip(old,new,strict=True):
    assert {k:v for k,v in x.items() if k!='trace'}=={k:v for k,v in y.items() if k!='trace'}
    assert len(x['trace'])==len(y['trace'])==30
    f=lambda r:{k:v for k,v in r.items() if k!='visuals'}
    assert list(map(f,x['trace']))==list(map(f,y['trace'])),x['team']
    v=lambda a,k:[(i,m) for i,t in enumerate(a['trace']) for m in t['visuals'] if m['key']==k]
    assert not v(x,'iron')
    actual=v(y,'iron');pre=v(x,'summon_circle')+v(x,'summon_circle_red')
    assert v(x,'grave')==v(y,'grave') and v(y,'grave')
    assert all(not r['errors'] for r in y['trace'])
    if x['kind']=='fresh':
        assert pre and actual and not v(y,'summon_circle') and not v(y,'summon_circle_red')
        assert actual[0][0]==pre[0][0] and actual[-1][0]<=8
        assert all(m['w']<=58 and m['dir']==(-1 if y['team']=='enemy' else 1) for _,m in actual)
        assert not y['trace'][-1]['alive']
    else:
        assert not actual and x['trace']==y['trace']
    out.append(dict(case=[x[k] for k in ('w','team','lane','kind')],steps=30,oldRingFrames=len(pre),newIronFrames=len(actual),sameCombatAndGrave=True,graveFrames=len(v(y,'grave'))))
print(json.dumps(dict(cases=out,fallbackExact=True),indent=2))
