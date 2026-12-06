import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text()); assert (d['fps'],d['first'],d['last'],d['sha'])==(30,1,84,'d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d')
a=d['frames'];ref=a[0];base=list(map(float,sys.argv[3:])) or [70,158,193,170]
def clamp(x,a,b):return max(a,min(x,b))
out=[]
for i,f in enumerate(a):
 def diff(k,j):return (f[k][j]-f['pelvis'][j])-(ref[k][j]-ref['pelvis'][j])
 crouch=ref['pelvis'][2]-f['pelvis'][2]
 out.append([round(v,5) for v in [i,base[0]+clamp(diff('hand_l',1)*57,-17,14),base[1]+clamp((crouch-diff('hand_l',2))*44,-2,21),0,base[2]+clamp(diff('hand_r',1)*60,-8,36),base[3]+clamp((crouch-diff('hand_r',2))*51,-2,25),0,0,min(.88,i*.16,(83-i)*.075)]])
Path(sys.argv[2]).write_text(json.dumps(out,separators=(',',':'))+'\n')
