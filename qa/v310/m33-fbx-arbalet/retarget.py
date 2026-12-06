import json
from pathlib import Path
H=Path(__file__).parent;j=json.loads((H/'bones.json').read_text())
assert j['fps']==30 and j['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
a=j['actions']['Ranged_2H_Shoot']['values'];assert len(a)==33;b=a[0];o=[]
c=lambda x,l,h:max(l,min(h,x))
for i,r in enumerate(a):
 def d(k,v):return (r[k][v]-r['hips'][v])-(b[k][v]-b['hips'][v])
 o.append([round(e,6) for e in (i,105+c(-d('handslot.r',1)*39,0,20),148+c(-d('handslot.r',2)*72,-35,6),0,170+c(-d('handslot.l',1)*94,-16,12),152+c(-d('handslot.l',2)*88,-31,4),0,0,min(.84,i*.13,(32-i)*.23))])
(H/'keys.json').write_text(json.dumps(o,separators=(',',':'))+'\n')
