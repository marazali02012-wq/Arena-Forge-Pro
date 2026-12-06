import json,sys
from collections import Counter
from pathlib import Path
A,B=[json.loads(Path(x).read_text()) for x in sys.argv[1:]]
assert A['low']==B['low'] and len(A['rows'])==len(B['rows']) and A['rows']
visual={'mesh','layer','atlas','failCount','oldPortals'}
for a,b in zip(A['rows'],B['rows']):
 assert a['key']==b['key']
 assert {k:v for k,v in a['pre'].items() if k!='real'}=={k:v for k,v in b['pre'].items() if k!='real'}
 assert len(a['trace'])==len(b['trace'])
 C=Counter(ticks=0,draws=0,rendered=0,paints=0,oldOpen=0,oldRetained=0,rollbacks=0,sixPortal=0)
 for i,(x,y) in enumerate(zip(a['trace'],b['trace'])):
  assert {k:v for k,v in x.items() if k not in visual}=={k:v for k,v in y.items() if k not in visual},(a['key'],i,x,y)
  C.update(ticks=1,draws=len(y['mesh']),rendered=int(y['render']),paints=y['layer'],oldOpen=min(x['atlas'],y['atlas']),
    oldRetained=len(y['oldPortals']),rollbacks=y['failCount'],sixPortal=int(len(y['mesh'])==6))
 print(json.dumps(dict(case=a['key'],low=A['low'],**C),ensure_ascii=False))
