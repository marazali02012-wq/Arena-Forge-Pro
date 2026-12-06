import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text());a=d['actions']['Fishing_Tug']['values']
assert d['fps']==30 and len(a)==58 and d['sha256']=='83fe62f77d03caa1b221d3ce1e7b9377f486cff978204061784f9944caa00a32'
v=[[z['handslot.r'][i]-z['hips'][i] for i in (1,2)] for z in a]
b=v[0];c=lambda x,l,h:max(l,min(h,x))
p=[[round(c(-2.2*(x[0]-b[0]),-.6,.8),6),round(c(2.8*(x[1]-b[1]),-.65,.75),6)] for x in v]
assert len(set(map(tuple,p)))>10
Path(sys.argv[2]).write_text(json.dumps(p,separators=(',',':'))+'\n')
