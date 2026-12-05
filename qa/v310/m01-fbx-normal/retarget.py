"""Pull one strike from FBX Sword_Regular_C without the first strike or root motion."""
from pathlib import Path
import hashlib,json,math,sys
p=Path(sys.argv[1]);s=json.loads(p.read_text())
assert s['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
f=s['actions']['Sword_Regular_C']
assert s['fps']==30 and f['first']==1 and f['last']==61
def angle(a,b):return math.degrees(math.atan2(a[2]-b[2],b[1]-a[1]))
phase=[(-1,11,0),(-.86,13,.37),(-.70,15,.72),(-.53,17,1),(-.33,18,1),(-.21,19,1),(-.08,20,1),(0,21,1),
       (.12,22,1),(.23,24,.9),(.36,29,.68),(.50,35,.45),(.66,43,.28),(.83,52,.12),(1,61,0)]
keys=[]
for t,i,w in phase:
 r=f['frames'][i-1]
 h=r['pelvis'];p=r['hand_r'];b=r['middle_01_r'];z=r['spine_03']
 # Same stock two-hand grip coordinates as M01 special, independently sampled from C.
 x=131+27*(p[1]-h[1]); y=136-25*(p[2]-h[2]);a=angle(p,b)-7
 # Unwrap over the raised pose, then narrow only the exact contact pitch.
 if keys:
  while a-keys[-1][3]>180:a-=360
  while a-keys[-1][3]<-180:a+=360
 dy=max(0,min(7,(.87-h[2])*23))
 lean=max(-13,min(13,(angle(h,z)+90)*.43))
 keys.append([round(q,5) for q in (t,x,y,a,dy,lean,w)])
out={'fbxSHA256':s['sha256'],'clip':'Sword_Regular_C','fps':30,'sourceFrames':[v[1] for v in phase],'contactFrame':21,'keys':keys}
Path('normal-keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
