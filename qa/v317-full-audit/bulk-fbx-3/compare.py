import json,sys
from pathlib import Path
A,B=(json.loads(Path(x).read_text()) for x in sys.argv[1:3])
summary=[]
assert len(A['runs'])==len(B['runs'])==2
for a,b in zip(A['runs'],B['runs']):
 assert a['w']==b['w'] and a['team']==b['team'] and not a['errors'] and not b['errors']
 for id,after in b['real'].items():
  before=a['real'][id]
  assert len(before)==len(after)==100
  assert [{k:v for k,v in d.items() if k!='paint'} for d in before]==[{k:v for k,v in d.items() if k!='paint'} for d in after]
  poses=[r['paint'] for r in after if r['paint']]
  assert len({p[0] for p in poses})>=5
  vis=b['visual'][id]
  assert all(r['paint'] for r in vis[:6]) and not any(r['paint'] for r in vis[6:])
  summary.append(dict(w=b['w'],team=b['team'],id=id,matched_engine_steps=len(after),activated_frames=len(poses),confirmed_reflection=any(r['fan'][1]>0 for r in after),tempo_applied=any((r['tempo'] or [0])[0]==.73 for r in after)))
assert all(x['tempo_applied'] if 'mantar' in x['id'] else x['confirmed_reflection'] for x in summary)
print(json.dumps(dict(base=A['sha'],candidate=B['sha'],controlled_encounters=len(summary),matched_ticks=sum(x['matched_engine_steps'] for x in summary),runs=summary),indent=2))
