"""Project selected Quaternius FBX joint samples onto the stock sword sprite.
Source coordinates stay in source-frames.json, produced by sample_src.py.
Contact frame: strongest forward hand extension in the downstroke (A/B frame 8).
"""
import json,math
from pathlib import Path
A,Q=json.loads(Path('source-frames.json').read_text())
def angle(a,b):
 return math.degrees(math.atan2(a[2]-b[2],b[1]-a[1]))
def clip(data,name,seq):
 return [data['actions'][name]['frames'][i-1] for i in seq]
def roundv(x):return round(x,4)
def attack(data,name,recovery,seq):
 out=[]
 for t,n,i,w in seq:
  f=data['actions'][name if n=='s' else recovery]['frames'][i-1]
  h=f['pelvis'];r=f['hand_r'];z=f['middle_01_r'];s=f['spine_03']
  a=angle(r,z)
  a=a-7
  # Source motion is projected along world +Y; extents re-scaled to the original mitten/guard and arm reach.
  x=132+25*(r[1]-h[1])
  y=133-26*(r[2]-h[2])
  crouch=max(0,min(9,(.87-h[2])*25))
  lean=max(-15,min(15,(angle(h,s)+90)*.46))
  out.append(list(map(roundv,[t,x,y,a,crouch,lean,w])))
 return out
def flinch(data,name):
 fs=data['actions'][name]['frames']; end=fs[-1];out=[]
 for i,f in enumerate(fs):
  def axis(k,j):return angle(f[k],f[j])-angle(end[k],end[j])
  h=f['pelvis']
  def lift(side):
   # Extend an existing bend without moving the contact feet.
   return max(-13,min(13,axis('upperarm_'+side,'hand_'+side)*.35))
  lean=max(-19,min(19,axis('pelvis','spine_03')*1.35))
  head=max(-28,min(28,(axis('neck_01','Head')-axis('pelvis','spine_03'))*1.4))
  out.append(list(map(roundv,[i/(len(fs)-1),lean,head,max(-.006,min(.03,(end['pelvis'][2]-h[2])*.64)),lift('l'),lift('r')])))
 return out
lead=[(-.4355,'s',1,0),(-.36,'s',2,.52),(-.28,'s',3,.86),(-.20,'s',4,1),(-.135,'s',5,1),(-.085,'s',6,1),(-.042,'s',7,1),(0,'s',8,1),(.047,'s',9,1),(.089,'s',11,.96),(.13,'r',3,.84),(.17,'r',7,.60),(.215,'r',15,.29),(.245,'r',27,0)]
echo=[(-.100,'s',1,0),(-.073,'s',3,.65),(-.044,'s',5,1),(-.021,'s',7,1),(0,'s',8,1),(.042,'s',9,1),(.078,'s',11,.90),(.12,'r',7,.72),(.17,'r',16,.43),(.215,'r',24,.19),(.245,'r',31,0)]
out={'lead':attack(A,'Sword_Regular_A','Sword_Regular_A_Rec',lead),'echo':attack(A,'Sword_Regular_B','Sword_Regular_B_Rec',echo),'chest':flinch(Q,'Hit_Chest'),'head':flinch(Q,'Hit_Head')}
Path('m01-keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
print([(k,len(v)) for k,v in out.items()])
