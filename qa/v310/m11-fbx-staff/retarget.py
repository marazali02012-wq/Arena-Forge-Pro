"""Project real 30 fps FBX staff motion onto the existing original 2D artwork."""
from pathlib import Path
import json,sys,math
src=json.loads(Path(sys.argv[1]).read_text())
assert src['fps']==30 and src['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca'
plan={
'normal':('Melee_2H_Attack_Slice',[(-1,1,0),(-.86,3,.35),(-.71,5,.67),(-.54,8,.94),(-.32,11,1),(-.13,14,1),(0,16,1),(.13,18,1),(.30,22,.91),(.53,25,.72),(.72,28,.50),(.88,31,.22),(1,34,0)]),
'special':('Melee_2H_Attack_Stab',[(-1,1,0),(-.84,1,.42),(-.65,1,.77),(-.41,1,1),(-.23,1,1),(-.12,3,1),(-.045,5,1),(0,8,1),(.11,10,1),(.27,13,1),(.44,16,.79),(.62,26,.55),(.85,40,.25),(1,49,0)])}
out={}
for key,(clip,points) in plan.items():
 a=src['actions'][clip]; rows=[]
 for t,n,w in points:
  r=a['values'][n-a['first']]
  H,C,G,L=(r[k] for k in ('hips','chest','handslot.r','handslot.l'))
  dx,dy=G[1]-C[1],G[2]-C[2]
  b=r['basis.r'][1];angle=math.degrees(math.atan2(-b[2],-b[1]))
  if key=='normal':
   # Side-on 2D keeps the lantern head legible at the most foreshortened source key.
   angle=max(-112,min(35,angle+13)); x=155+47*(dx+.34);y=144-61*(dy+.25)
  else:
   a1=max(-.23,min(0,t))
   angle=angle-41*min(1,-a1/.23)-1
   x=149+54*(dx+.39);y=144-78*(dy+.25)-3*min(1,-a1/.23)
  left=min(116,100+41*(L[1]-C[1]+.52)); ly=144-48*(L[2]-C[2]+.14)
  dy=max(-4,min(7,(.44-H[2])*57))
  lean=max(-10,min(13,-math.degrees(math.atan2(C[1]-H[1],max(.001,C[2]-H[2])))*.60))
  rows.append([round(v,5) for v in (t,left,ly,angle,x,y,dy,lean,w,n)])
 out[key]={'clip':clip,'contact':next(n for t,n,_ in points if t==0),'keys':rows}
Path(__file__).with_name('keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
