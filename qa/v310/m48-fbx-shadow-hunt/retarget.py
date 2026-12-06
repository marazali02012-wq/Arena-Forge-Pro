import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text());assert (d['fps'],d['first'],d['last'],d['sha'])==(30,1,61,'d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d')
a=d['frames'];ref=a[0]
def cl(x,lo,hi):return max(lo,min(x,hi))
out=[]
for i,f in enumerate(a):
 def j(k,v):return (f[k][v]-f['pelvis'][v])-(ref[k][v]-ref['pelvis'][v])
 out.append([round(v,5) for v in (i,64+cl(j('hand_l',1)*52,-15,20),145+cl(-j('hand_l',2)*45,-16,13),0,198+cl(j('hand_r',1)*76,-27,29),150+cl(-j('hand_r',2)*63,-28,25),0,0,min(.88,i*.18,(60-i)*.11))])
Path(sys.argv[2]).write_text(json.dumps(out,separators=(',',':'))+'\n')
