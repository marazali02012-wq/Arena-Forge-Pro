import json,sys
from pathlib import Path
A,B=[json.loads(Path(x).read_text()) for x in sys.argv[1:]]
assert A['low']==B['low'] and len(A['rows'])==len(B['rows']) and A['rows']
visual={'mesh','layer','atlas','failCount'}
for a,b in zip(A['rows'],B['rows']):
 assert a['key']==b['key']
 assert {k:v for k,v in a['pre'].items() if k!='real'}=={k:v for k,v in b['pre'].items() if k!='real'}
 assert len(a['trace'])==len(b['trace'])
 c=dict(ticks=0,draws=0,rendered=0,paints=0,oldAtlas=0,rollbacks=0,oldZig=0)
 for i,(x,y) in enumerate(zip(a['trace'],b['trace'])):
  assert {k:v for k,v in x.items() if k not in visual}=={k:v for k,v in y.items() if k not in visual},(a['key'],i,[k for k in x if k not in visual and x[k]!=y[k]])
  assert x['atlas']==y['atlas'],(a['key'],i,'original atlas',x['atlas'],y['atlas'])
  c['ticks']+=1;c['draws']+=len(y['mesh']);c['rendered']+=y['render'];c['paints']+=y['layer']
  c['oldAtlas']+=min(x['atlas'],y['atlas']);c['rollbacks']+=y['failCount']
  c['oldZig']+=0
 print(json.dumps(dict(case=a['key'],low=A['low'],**c),ensure_ascii=False))
