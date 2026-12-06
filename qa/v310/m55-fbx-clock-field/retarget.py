import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text());a=d['actions']['Interact']['values']
assert d['fps']==30 and len(a)==40 and d['sha256']=='0a3420d6cbbf00694e625d84e55c2afbf0a7284c4280c46642f62f066dbd3950'
v=[[z['handslot.r'][i]-z['hips'][i] for i in (1,2)]+[z['basis.r'][0][2]] for z in a]
b=v[0]
def cl(x):return round(max(-.85,min(.85,x)),6)
p=[[cl((x-b[0])*-3.8),cl((z-b[1])*3.3),cl((t-b[2])*1.23)] for x,z,t in v]
assert len(set(map(tuple,p)))>20 and any(max(abs(x) for x in q)>.25 for q in p)
Path(sys.argv[2]).write_text(json.dumps(p,separators=(',',':'))+'\n')
