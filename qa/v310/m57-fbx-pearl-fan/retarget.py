import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text());a=d['actions']['Ranged_1H_Reload']['values']
assert d['fps']==30 and len(a)==36 and d['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
v=[[z['handslot.r'][i]-z['hips'][i] for i in (1,2)]+[z['basis.r'][0][2]] for z in a[:29]]
b=v[0];cl=lambda x:round(max(-1,min(1,x)),6)
p=[[cl((x-b[0])*-2.75),cl((z-b[1])*3.1),cl((t-b[2])*2.1)] for x,z,t in v]
assert len(set(map(tuple,p)))>24 and max(x[1] for x in p)>.75
Path(sys.argv[2]).write_text(json.dumps(p,separators=(',',':'))+'\n')
