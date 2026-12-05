"""Use real FBX forward hand reach, shoulder/head and opposite-arm counterweight.
Quaternius sword dash informs the first low thrust; retargeted KayKit stab
informs the normal jab and (mirrored recovery) second high thrust. No root travel.
"""
import json,sys
from pathlib import Path
ks,qs,out=map(Path,sys.argv[1:])
K=json.loads(ks.read_text())
Q=json.loads(qs.read_text())
assert Q['fps']==K['fps']==30 and Q['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
assert K['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca'
import math
def C(x,a,b):return min(b,max(a,x))
def f(t,i,w,kind,angle, elevation):
  q=kind=='dash'
  row=Q['actions']['Sword_Dash']['frames'][i-1] if q else K['actions']['Melee_2H_Attack_Stab']['values'][i-1]
  h,c,p,l=(row[k] for k in (('hand_r','spine_03','pelvis','hand_l') if q else ('handslot.r','chest','hips','handslot.l')))
  reach=C((h[1]-c[1]+(.2 if q else .38))*(28 if q else 63),-12,36)
  left=C(85+(l[1]-c[1])*(22 if q else 23),76,118)
  lh=C(153-(l[2]-c[2]+.2)*25,142,165)
  y=C(155+elevation-(h[2]-c[2]+.22)*23,125,170)
  dy=C(((.75 if q else .42)-p[2])*14,-3,5)
  lean=C((c[1]-p[1])*(36 if q else -50),-10,15)
  return [round(x,5) for x in (t,left,lh,angle,163+reach,y,dy,lean,w,i)]
spec={
'normal': [(-1,1,0,'stab',-80,0),(-.8,1,.42,'stab',-66,0),(-.54,1,.8,'stab',-44,2),(-.34,2,1,'stab',-27,1),(-.15,4,1,'stab',-12,0),(0,8,1,'stab',-8,-1),(.14,10,1,'stab',-8,-1),(.30,13,1,'stab',-18,0),(.50,15,.91,'stab',-37,0),(.70,22,.66,'stab',-56,0),(.88,38,.28,'stab',-75,0),(1,49,0,'stab',-80,0)],
'first': [(-1,1,0,'dash',-80,0),(-.80,2,.48,'dash',-84,0),(-.62,4,.85,'dash',-91,1),(-.39,6,1,'dash',-100,5),(-.23,7,1,'dash',-78,4),(-.14,8,1,'dash',-47,3),(-.06,9,1,'dash',-22,3),(0,10,1,'dash',-4,3),(.25,11,1,'dash',-5,3),(.50,12,1,'dash',-13,4),(.75,13,1,'dash',-29,0),(1,14,1,'dash',-48,-5)],
'second':[(0,2,1,'stab',-48,-4),(.33,4,1,'stab',-26,-10),(.68,6,1,'stab',-17,-11),(1,8,1,'stab',-12,-13),(1.22,10,1,'stab',-12,-12),(1.46,13,.9,'stab',-26,-10),(1.71,15,.68,'stab',-48,-5),(1.89,30,.35,'stab',-68,0),(2,49,0,'stab',-80,0)],
'cancel':[(0,2,1,'stab',-48,-4),(.30,14,.79,'stab',-54,-3),(.58,20,.56,'stab',-67,0),(.85,35,.24,'stab',-77,0),(1,49,0,'stab',-80,0)]}
keys={k:[f(*r) for r in rows] for k,rows in spec.items()}
out.write_text(json.dumps(keys,separators=(',',':'))+'\n')
