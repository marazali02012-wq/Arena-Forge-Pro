import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text())
assert d['fps']==30 and d['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca'
a=d['actions']['Melee_2H_Attack_Stab']['values']
assert len(a)==49
v=[[z['handslot.r'][i]-z['hips'][i] for i in (1,2)]+[z['basis.r'][0][2]] for z in a[2:35]]
b=v[0]
def cl(x):return round(max(-.95,min(.95,x)),6)
p=[[cl(-3.0*(x-b[0])),cl(4.1*(z-b[1])),cl(2.0*(t-b[2]))] for x,z,t in v]
assert len(set(map(tuple,p)))>26 and max(abs(x) for q in p for x in q)>.55
Path(sys.argv[2]).write_text(json.dumps(p,separators=(',',':'))+'\n')
