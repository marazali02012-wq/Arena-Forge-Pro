"""Compare the in-game render probe, keeping movement and damage identical."""
import collections
import json
import sys
from pathlib import Path

a, b = (json.loads(Path(p).read_text()) for p in sys.argv[1:3])
assert a['hash']=='c49e8dce28f80b85754f8ffeb0d36d45069311b0406aa6658fcb9f13941a4def'
assert b['hash']=='29913518e767971aac2cd970ca77d316e86f999c03823154ddac0ec177436bc1'
assert a['errors']==b['errors']==[]
assert len(a['cases'])==len(b['cases'])==18
count=collections.defaultdict(lambda:dict(comparisons=0,approach_frames=0,before_legs=0,after_legs=0))
for A,B in zip(a['cases'],b['cases']):
    assert all(A[t]==B[t] for t in ['type','team','lane','setup','mode','hits'])
    assert A['hits']>0
    row=count[A['type']]
    row['comparisons']+=1
    for x,y in zip(A['trace'],B['trace']):
        for k in ('x','dist','aHp','bHp','hits','eng','windup','move','errors'):
            assert x[k]==y[k],(A['type'],k,x,y)
        if x['eng'] or x['stunned']:
            assert not (y['painted'] or 0)>.02
        moving_during_windup=x['windup'] and not x['eng'] and x['move']>.15
        if moving_during_windup:
            row['approach_frames']+=1
            row['before_legs']+=(x['painted'] or 0)>.02
            row['after_legs']+=(y['painted'] or 0)>.02
assert sum(x['approach_frames'] for x in count.values())==120
assert sum(x['before_legs'] for x in count.values())==0
assert sum(x['after_legs'] for x in count.values())==120
modes={}
if len(sys.argv)>3:
    for mode in ['tower','arena']:
        data=json.loads((Path(sys.argv[3])/f'{mode}.json').read_text())
        assert data['sha']==b['hash'] and len(data['tally'])==1 and not data['summary']['playing'] and not data['errors'] and not data['summary']['errors']
        modes[mode]={'finished':True,'won':data['tally'][0]['result']}
print(json.dumps(dict(fixtures=count,matches=modes),indent=2))
