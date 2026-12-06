import json
from pathlib import Path
h=Path(__file__).parent;j=json.loads((h/'bones.json').read_text())
assert j['fps']==30 and j['sha256']=='0a3420d6cbbf00694e625d84e55c2afbf0a7284c4280c46642f62f066dbd3950'
a=j['actions']['Throw']['values'];assert len(a)==42
o=[];b=a[0]
for i,r in enumerate(a):
 def d(k,y):return (r[k][y]-r['hips'][y])-(b[k][y]-b['hips'][y])
 lean=max(-.16,min(.26,-1.28*d('chest',1)-.09*d('handslot.r',1)))
 o.append(round(lean,6))
(h/'keys.json').write_text(json.dumps(o,separators=(',',':'))+'\n')
