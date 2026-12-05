"""Retarget CC0 30 fps Sword_Regular_B to the original left-handed M16 drawing."""
import json,math
from pathlib import Path
H=Path(__file__).parent
D=json.loads((H/'ual-samples.json').read_text())
assert D['fps']==30 and D['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
F=D['actions']['Sword_Regular_B']['frames']; assert len(F)==17
C=lambda a,x,y:max(x,min(a,y))
# Impact uses frame 8, the large forward acceleration in the sampled sword wrist.
spec=[(-1,1,0,-112),(-.82,2,.36,-124),(-.66,3,.72,-145),(-.48,4,.9,-163),(-.31,5,1,-174),(-.16,6,1,-148),(-.06,7,1,-81),(0,8,1,-22),(.14,9,1,9),(.30,10,.9,19),(.46,11,.75,3),(.61,13,.54,-32),(.80,15,.28,-82),(1,17,0,-112)]
rows=[]
for t,i,w,a in spec:
 f,b=F[i-1],F[0]
 def local(n,k):
  r='pelvis'
  return (f[n][k]-f[r][k])-(b[n][k]-b[r][k])
 dx=C(local('hand_r',1)*65,-16,41)
 ly=C(-local('hand_r',2)*15,-4,13)
 sx=C(local('hand_l',1)*11,-4,8)
 sy=C(-local('hand_l',2)*9,-4,6)
 dy=C((b['pelvis'][2]-f['pelvis'][2])*34,-1,5)
 lean=C(local('spine_03',1)*33,-5,10)
 rows.append([round(v,6) for v in (t,88+dx,167+ly,a,164+sx,167+sy,dy,lean,w,i)])
(H/'keys.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
