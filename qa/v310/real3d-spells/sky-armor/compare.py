import json,sys
from pathlib import Path
A,B=map(lambda x:json.loads(Path(x).read_text()),sys.argv[1:])
assert A['low']==B['low']
assert len(A['rows'])==len(B['rows']) and A['rows']
visual={'receipt','mesh','rings','layer','atlas','failCount'}
for a,b in zip(A['rows'],B['rows']):
 assert a['key']==b['key']
 assert {k:v for k,v in a['pre'].items() if k!='real'}=={k:v for k,v in b['pre'].items() if k!='real'}
 assert len(a['trace'])==len(b['trace'])
 counts=dict(ticks=0,rendered=0,draws=0,rollbacks=0,retained_atlas=0,protected_with_2d=0,paints=0,shared_with_chain=0)
 for i,(x,y) in enumerate(zip(a['trace'],b['trace'])):
  assert {k:v for k,v in x.items() if k not in visual}=={k:v for k,v in y.items() if k not in visual},(a['key'],i,x,y)
  counts['ticks']+=1
  counts['rendered']+=y['render']
  counts['draws']+=len(y['mesh'])
  counts['rollbacks']+=y['failCount']
  counts['retained_atlas']+=min(len(x['atlas']),len(y['atlas']))
  counts['protected_with_2d']+=len(y['rings'])
  counts['paints']+=y['layer']
  if y['casts'][1] and y['casts'][1][0]=='va_chain' and y['mesh'] and y['layer']==1:
   e=y['casts'][1]
   counts['shared_with_chain']+= int(e[5]+.04<=y['now']<e[6] or (e[7] and e[6]<=y['now']<e[6]+.6))
 print(json.dumps(dict(case=a['key'],low=A['low'],**counts),ensure_ascii=False))
