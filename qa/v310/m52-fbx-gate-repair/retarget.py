import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text());a=d['actions']['Lockpick']['values']
assert d['fps']==30 and len(a)==91 and d['sha256']=='83fe62f77d03caa1b221d3ce1e7b9377f486cff978204061784f9944caa00a32'
A=[[(v['handslot.r'][i]+v['handslot.l'][i])*.5-v['hips'][i] for i in (1,2)] for v in a]
b=A[0];cl=lambda x,l,h:max(l,min(h,x))
out=[[round(cl(-2.5*(p[0]-b[0]),-.6,.8),6),round(cl(3.2*(p[1]-b[1]),-.6,.8),6)] for p in A]
assert len(set(map(tuple,out)))>12
Path(sys.argv[2]).write_text(json.dumps(out,separators=(',',':'))+'\n')
