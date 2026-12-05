"""Retarget two real KayKit 30 fps one-handed FBX clips, preserving the Arena art."""
from pathlib import Path
import json,sys,math
data=json.loads(Path(sys.argv[1]).read_text())
assert data["fps"]==30 and data["sha256"]=="018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca"
plans={
 "normal":("Melee_1H_Attack_Slice_Horizontal",[(-1,1,0),(-.82,3,.36),(-.63,5,.72),(-.44,7,.88),(-.25,9,.96),(-.08,10,1),(0,11,1),(.11,13,1),(.26,16,.95),(.46,21,.77),(.65,26,.52),(.83,32,.28),(1,40,0)]),
 "special":("Melee_1H_Attack_Chop",[(-1,1,0),(-.86,4,.42),(-.67,7,.78),(-.46,10,1),(-.27,14,1),(-.12,17,1),(-.055,18,1),(0,19,1),(.1,20,1),(.25,22,.95),(.45,25,.79),(.65,28,.54),(.84,31,.27),(1,33,0)])}
keys={}
for kind,(name,phases) in plans.items():
 action=data["actions"][name];rows=[]
 for t,n,w in phases:
  r=action["values"][n-action["first"]];C,H,G,F=(r[k] for k in ("chest","hips","handslot.r","handslot.l"))
  a=r["basis.r"][1]; angle=math.degrees(math.atan2(-a[2],-a[1]))
  # The one-handed horizontal swing crosses the camera plane; constrain foreshortened roll
  # and smoothly retain a visible 2D sword rather than rotating the whole sprite.
  if kind=="normal":
   angle=max(-67,min(67,angle)) if n<=7 else max(-34,min(68,angle))
   u=137+52*(G[1]-C[1]+.11); v=151-57*(G[2]-C[2]+.30)
  else:
   angle=max(-104,min(49,angle))+14
   u=149+55*(G[1]-C[1]+.32); v=149-70*(G[2]-C[2]+.25)
  l=58+42*(F[1]-C[1]-.02); ly=154-51*(F[2]-C[2]+.32)
  dy=max(-3,min(6,(.435-H[2])*46))
  tilt=max(-11,min(13,-math.degrees(math.atan2(C[1]-H[1],max(.001,C[2]-H[2])))*.64))
  rows.append([round(x,5) for x in (t,l,ly,angle+18,u,v,dy,tilt,w,n)])
 keys[kind]={"source":name,"contact":next(n for t,n,_ in phases if t==0),"keys":rows}
Path(__file__).with_name("keys.json").write_text(json.dumps(keys,separators=(",",":"))+"\n")
