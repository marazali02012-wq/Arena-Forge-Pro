import json,math
from pathlib import Path
H=Path(__file__).parent;J=json.loads((H/'ual-samples.json').read_text())
assert J['fps']==30 and J['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
C=lambda a,x,y:max(x,min(a,y))
spec={
 'ridge':('Sword_Heavy_Combo',[(-1,7,0,33),(-.83,8,.4,28),(-.66,9,.72,16),(-.49,10,.89,0),(-.31,11,1,-16),(-.17,12,1,-18),(-.06,13,1,16),(0,15,1,39),(.13,16,1,55),(.29,17,.86,51),(.49,20,.63,42),(.69,22,.40,39),(.85,24,.22,34),(1,26,0,33)]),
 'normal':('Sword_Regular_A_Rec',[(-1,1,0,33),(-.83,3,.41,15),(-.67,5,.78,-30),(-.49,7,.96,-49),(-.25,9,1,-33),(-.11,10,1,-19),(0,11,1,8),(.15,12,1,23),(.31,14,.88,33),(.50,17,.63,42),(.69,21,.41,44),(.84,25,.22,37),(1,30,0,33)])
}
out={}
for k,(clip,rows) in spec.items():
 f=J['actions'][clip]['frames'];B=f[rows[0][1]-1];out[k]=[]
 for t,j,w,angle in rows:
  x=f[j-1]; r='pelvis'
  def D(n,q):return (x[n][q]-x[r][q])-(B[n][q]-B[r][q])
  def axis(fr):return math.degrees(math.atan2(fr['hand_r'][2]-fr['middle_01_r'][2],fr['middle_01_r'][1]-fr['hand_r'][1]))
  a=angle+C(((axis(x)-axis(B)+180)%360-180)*.10,-9,9)*w
  lx=75+C(D('hand_r',1)*31-D('hand_r',0)*4,-14,40)
  ly=151+C(-D('hand_r',2)*26,-23,16)
  rx=188+C(D('hand_l',1)*13,-9,11);ry=148+C(-D('hand_l',2)*12,-10,9)
  dy=C((B[r][2]-x[r][2])*37,0,8);lean=C(D('spine_03',1)*44,-7,11)
  out[k].append([round(v,6) for v in (t,lx,ly,a,rx,ry,dy,lean,w,j)])
(H/'keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
