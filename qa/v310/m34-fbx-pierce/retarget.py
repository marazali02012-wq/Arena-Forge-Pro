import json
from pathlib import Path
H=Path(__file__).parent;j=json.loads((H/'bones.json').read_text())
assert j['fps']==30 and j['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
a=j['actions']['Ranged_1H_Shoot']['values'];assert len(a)==33;b=a[0];o=[]
c=lambda x,l,h:max(l,min(h,x))
for i,r in enumerate(a):
 def d(k,v):return (r[k][v]-r['hips'][v])-(b[k][v]-b['hips'][v])
 o.append([round(e,6) for e in (i,90+c(-d('handslot.l',1)*28,-12,5),155+c(-d('handslot.l',2)*31,-7,6),0,175+c(-d('handslot.r',1)*52,0,24),169+c(-d('handslot.r',2)*101,-46,0),0,0,min(.83,i*.12,(32-i)*.138))])
(H/'keys.json').write_text(json.dumps(o,separators=(',',':'))+'\n')
