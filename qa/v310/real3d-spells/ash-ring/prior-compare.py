import json
from pathlib import Path
for label in ['prior','meteor']:
 a,b=(json.loads(Path(label+'-'+d+'/result.json').read_text()) for d in ['old','new'])
 assert len(a['rows'])==len(b['rows'])==1
 p,q=(x['rows'][0] for x in (a,b))
 x,y=(x0['tr'] for x0 in [p,q])
 assert p['key']==q['key'] and len(x)==len(y)
 diff=set()
 for r,s in zip(x,y):
  for k in r:
   if r[k]!=s[k]: diff.add(k)
 assert not diff-{'vis'}, (label,sorted(diff))
 print(label, p['key'],len(x),'tick','raw exact' if not diff else 'eş; ayrı bağımsız görsel zemin Y farklı')
