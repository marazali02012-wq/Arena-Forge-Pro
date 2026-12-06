import json
from pathlib import Path
H=Path(__file__).parent;j=json.loads((H/'bones.json').read_text())
assert j['fps']==30 and j['sha256']=='3bb5980c055107e01d3ab5f6bbd30f988a39ccf9d9f338e0949fd5c563802c14'
a=j['actions']['Hit_A']['values'];assert len(a)==22
base=a[0]['chest'][1]-a[0]['hips'][1]
out=[]
for i,r in enumerate(a):
 c=(r['chest'][1]-r['hips'][1])-base
 d=max(-.11,min(.26,c*2.0))*min(1,(21-i)*.19)
 out.append(round(d,6))
(H/'keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
