import json
from pathlib import Path
H=Path(__file__).parent;j=json.loads((H/'bones.json').read_text())
assert j['fps']==30 and j['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
rows=j['actions']['Ranged_2H_Shooting']['values'];assert len(rows)==33
a=rows[0];out=[]
cl=lambda n,l,h:max(l,min(h,n))
for i,r in enumerate(rows):
 def d(k,n):return (r[k][n]-r['hips'][n])-(a[k][n]-a['hips'][n])
 out.append([round(x,6) for x in (i,120+cl(-d('handslot.r',1)*170,-10,12),147+cl(-d('handslot.r',2)*180,-9,9),0,178+cl(-d('handslot.l',1)*190,-13,13),140+cl(-d('handslot.l',2)*150,-9,11),0,0,.85)])
(H/'keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
