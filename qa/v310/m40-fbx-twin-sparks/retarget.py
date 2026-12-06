import json
from pathlib import Path
h=Path(__file__).parent;j=json.loads((h/'bones.json').read_text())
assert j['fps']==30 and j['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
a=j['actions']['Ranged_Magic_Spellcasting_Long']['values'];assert len(a)==77
b=a[0];rows=[];cl=lambda n,l,u:max(l,min(u,n))
for i,r in enumerate(a):
 def d(k,y):return (r[k][y]-r['hips'][y])-(b[k][y]-b['hips'][y])
 rows.append([round(x,6) for x in (i,73+cl(-d('handslot.l',1)*95,-14,17),174+cl(-d('handslot.l',2)*116,-29,10),0,
   172+cl(-d('handslot.r',1)*76,-13,31),147+cl(-d('handslot.r',2)*104,-30,12),0,0,min(.80,i*.133,(76-i)*.121))])
(h/'keys.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
