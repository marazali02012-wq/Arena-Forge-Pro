import json,sys
from pathlib import Path
from collections import Counter
MODES={'arena','flag','tower','boss','campaign','sky','echo','dark','secret'}
SHAS=['fe31047ab0a43fda3ce35fa0c3e3dd493fb8eb7b9fdd8e90da47acc061fd408e','d4f3db35f3f2214f6e640c58426fa7650805f0f2213cdb60f2f8405338cf0f02']
SEEDS={51150+i*131 for i in range(20)}
def read(folder,sha):
 result={}
 for f in sorted(Path(folder).rglob('*.json')):
  if f.stem not in MODES:continue
  d=json.loads(f.read_text());key=(d['mode'],d['seed'])
  assert d['sha']==sha and key not in result
  assert not d.get('error') and not d['errors'] and not d['summary']['errors']
  assert len(d['tally'])==1 and not d['summary']['playing']
  assert d['moves']
  result[key]=d
 return result
def semantic(x):
 t=x['tally'][0]
 return {
   'terminal':[t['result'],t['why']],
   'state':{k:x['summary'][k] for k in ('ally','enemy','actors','wave','units','bossDue','bosses','flag','graves','playing','paused')},
   'playerMoves':[{k:v for k,v in x.items() if k!='at'} for x in x['moves']],
   'botMoves':[{k:b.get(k) for k in ('type','lane','ok')} for b in x['botActions']],
   'outsideRequests':x['outgoing'],
 }
a,b=[read(p,s) for p,s in zip(sys.argv[1:3],SHAS)]
assert set(a)=={(m,s) for m in MODES for s in SEEDS},'old matrix missing'
diff=[]
for k in sorted(a.keys()&b.keys()):
 left,right=map(semantic,(a[k],b[k]))
 changes=[f for f in left if left[f]!=right[f]]
 if changes:diff.append([*k,changes])
print(json.dumps({'available':dict(Counter(k[0] for k in b)), 'paired':len(a.keys()&b.keys()), 'matches':len(a.keys()&b.keys())-len(diff), 'terminalChanges':sum('terminal' in x[2] for x in diff),'differences':diff},indent=2))
sys.exit(bool(diff) or len(b)!=180)
