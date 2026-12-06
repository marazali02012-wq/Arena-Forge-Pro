import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text());a=d['actions']['Melee_Hook']['frames']
assert len(a)==15 and d['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
v=[[r['hand_r'][i]-r['spine_03'][i] for i in range(3)] for r in a];b=v[0]
scale=max(max(abs(x[i]-b[i]) for i in range(3)) for x in v)
assert scale>.10
def cr(x):return round(max(-1,min(1,x)),6)
p=[[cr(1.07*(x-b[0])/scale),cr((y-b[1])/scale),cr((z-b[2])/scale)] for x,y,z in v]
assert len(set(map(tuple,p)))>=12
Path(sys.argv[2]).write_text(json.dumps(p,separators=(',',':'))+'\n')
