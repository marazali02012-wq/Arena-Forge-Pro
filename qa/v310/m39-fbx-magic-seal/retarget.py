import json
from pathlib import Path
h=Path(__file__).parent;j=json.loads((h/'bones.json').read_text())
assert j['fps']==30 and j['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
a=j['actions']['Ranged_Magic_Spellcasting']['values'];assert len(a)==21
b=a[0];rows=[]
cl=lambda n,l,u:max(l,min(u,n))
for i,r in enumerate(a):
 def d(k,y):return (r[k][y]-r['hips'][y])-(b[k][y]-b['hips'][y])
 rows.append([round(x,6) for x in (i,84+cl(d('handslot.l',1)*38,-5,5),118+cl(-d('handslot.l',2)*64,-6,4),0,
   164+cl(d('handslot.r',1)*134,-18,17),125+cl(-d('handslot.r',2)*105,-11,20),0,0,min(.81,i*.23,(20-i)*.22))])
(h/'keys.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
