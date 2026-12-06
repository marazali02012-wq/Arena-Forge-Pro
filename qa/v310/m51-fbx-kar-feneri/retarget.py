import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text()); a=d['actions']['Ranged_Magic_Raise']['values']
assert d['fps']==30 and len(a)==64 and d['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
A=[[v['handslot.r'][i]-v['hips'][i] for i in (1,2)] for v in a]
base=A[0];cl=lambda x,l,h:max(l,min(h,x))
out=[[round(cl(-1.8*(p[0]-base[0]),-.55,.68),6),round(cl(1.2*(p[1]-base[1]),-.55,.78),6)] for p in A]
assert len(set(map(tuple,out)))>8
Path(sys.argv[2]).write_text(json.dumps(out,separators=(',',':'))+'\n')
