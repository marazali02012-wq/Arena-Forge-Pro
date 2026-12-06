import json
from pathlib import Path
H=Path(__file__).parent
j=json.loads((H/'bones.json').read_text())
assert j['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4' and j['fps']==30
d,r=[j['actions']['Ranged_Bow_'+k]['values'] for k in ['Draw','Release']]
assert len(d)==len(r)==41
rows=[]
def clamp(x,a,b):return max(a,min(b,x))
for i,v in enumerate(d+r):
 def D(k,n):return (v[k][n]-v['hips'][n])-(d[0][k][n]-d[0]['hips'][n])
 # Source carries bow in L; game bow is R. Project each role, not bone names.
 def delta(k):
  return clamp(-D(k,1),-1,1),clamp(D(k,2),-.6,.6)
 fx,fy=delta('handslot.l'); px,py=delta('handslot.r')
 influence=min(1,i/12,(81-i)/20)*.92
 rows.append([round(k,6) for k in (i,fx,fy,px,py,influence)])
(H/'keys.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
