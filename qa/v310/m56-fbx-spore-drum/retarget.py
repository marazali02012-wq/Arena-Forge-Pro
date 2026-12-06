import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text());a=d['actions']['Working_B']['values']
assert d['fps']==30 and len(a)==77 and d['sha256']=='83fe62f77d03caa1b221d3ce1e7b9377f486cff978204061784f9944caa00a32'
r=a[7:22];cl=lambda x:round(max(-1,min(1,x)),6)
v=[[z['handslot.r'][i]-z['hips'][i] for i in (1,2)] for z in r]
p=[[cl((y-v[0][0])*-5),cl((z-v[0][1])*1.8),cl(o['basis.r'][0][2])] for (y,z),o in zip(v,r)]
assert len(set(map(tuple,p)))==15 and max(x[1] for x in p)>.6
Path(sys.argv[2]).write_text(json.dumps(p,separators=(',',':'))+'\n')
