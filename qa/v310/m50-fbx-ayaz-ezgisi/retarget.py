import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text()); a=d['actions']['Ranged_2H_Aiming']['values']
assert d['fps']==30 and len(a)==49 and d['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
A=[]
for v in a:
 l,r,h=v['handslot.l'],v['handslot.r'],v['hips']
 A.append([(l[i]+r[i])*.5-h[i] for i in (1,2)])
base=A[0]
cl=lambda x,l,h:max(l,min(h,x))
out=[[round(cl(-2.4*(p[0]-base[0]),-.65,.85),6),round(cl(3.1*(p[1]-base[1]),-.65,.85),6)] for p in A]
assert len(set(map(tuple,out)))>8
Path(sys.argv[2]).write_text(json.dumps(out,separators=(',',':'))+'\n')
