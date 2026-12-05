"""Project KayKit 30-fps hand slot basis onto the original M09 hammer+gait rig."""
from pathlib import Path
import json,sys,math
p=Path(__file__).parent
s=json.loads(Path(sys.argv[1]).read_text())
assert s['fps']==30 and s['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca'
plan=[
('normal','Melee_1H_Attack_Slice_Diagonal',[(-1,1,0),(-.8,3,.42),(-.62,5,.78),(-.45,7,1),(-.22,11,1),(-.09,13,1),(0,15,1),(.13,16,1),(.25,18,.94),(.43,21,.75),(.65,25,.49),(.82,28,.25),(1,31,0)]),
('special','Melee_2H_Attack_Chop',[(-1,1,0),(-.87,5,.43),(-.69,9,.82),(-.5,14,1),(-.32,18,1),(-.22,21,1),(-.12,23,1),(-.055,25,1),(0,27,1),(.1,28,1),(.23,30,.98),(.48,34,.80),(.68,39,.52),(.85,44,.24),(1,50,0)])]
db={}
for kind,clip,phase in plan:
 a=s['actions'][clip]
 rows=[]
 for t,n,w in phase:
  r=a['values'][n-a['first']];H=r['hips'];C=r['chest'];R=r['handslot.r'];L=r['handslot.l']
  x,y=R[1]-C[1],R[2]-C[2]
  ax=r['basis.r'][1];ang=math.degrees(math.atan2(-ax[2],-ax[1]))
  if kind=='normal':
   u,v=130+65*(x+.11),136-63*(y+.32)
   armx,army=205+(L[1]-C[1]-.02)*32,156-(L[2]-C[2]+.32)*45
  else:
   u,v=142+36*(x+.39),132-83*(y+.25)
   # Two hand contact kept on the same rigid hammer handle. Source wrist separation changes projection.
   sep=max(8,min(17,62*math.hypot(L[1]-R[1],L[2]-R[2])))
   armx,army=u+sep*math.cos(math.radians(ang)),v+sep*math.sin(math.radians(ang))
  lean=max(-11,min(15,-math.degrees(math.atan2(C[1]-H[1],max(.001,C[2]-H[2])))*.55))
  dy=max(-3,min(9,(.435-H[2])*60))
  rows.append([round(k,5) for k in [t,u,v,ang,armx,army,dy,lean,w,n]])
 db[kind]={'clip':clip,'contact':next(n for t,n,w in phase if t==0),'keys':rows}
(p/'keys.json').write_text(json.dumps(db,separators=(',',':'))+'\n')
