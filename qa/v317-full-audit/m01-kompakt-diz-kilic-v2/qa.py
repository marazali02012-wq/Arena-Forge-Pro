import json,hashlib,math,sys
from pathlib import Path
from PIL import Image
import numpy as np
from scipy import ndimage as ndi
d=Path(sys.argv[1]).resolve()
sys.argv=[str(d/'tune/rig.py'),str(d),'still']
def load(path):
 s=path.read_text().split("if len(sys.argv)>2 and sys.argv[2]=='frames':")[0]
 if "elif len(sys.argv)>2 and sys.argv[2]=='still':" in s:s=s.split("elif len(sys.argv)>2 and sys.argv[2]=='still':")[0]
 ns={};exec(compile(s,str(path),'exec'),ns);return ns
old=load(d/'tune/rig-before.py')
new=load(d/'tune/rig.py')
def bend(hip,k,a):
 q=(a-hip)/np.linalg.norm(a-hip)
 n=np.array([q[1],-q[0]])
 return float((k-hip)@n)
metrics={}
for name,r in [('before',old),('after',new)]:
 D=[];foot=[];touch=[];vis=[];anchors={}
 for k in range(44):
  clip,chest,head,neck,p,lean,legs,arms,grip,phi,climb=r['position']('walk',(k%22)/21,225+k*2.65,anchors)
  for s,(hip,knee,ankle,rot,isdown,fy) in legs.items():
   D.append(bend(hip,knee,ankle))
  foot.append(legs)
 for i in range(27):
  clip,chest,head,neck,p,lean,legs,arms,grip,phi,climb=r['position']('attack',i/26,225,{})
  M=r['R'](phi-r['SWORD_NORMAL'])
  # Compare the blade's opaque pixels against the painted visor's centerline.
  im=r['I']['sword']; sy,sx=np.where(np.array(im)[:,:,3]>180)
  blade=(np.stack((sx,sy),axis=1)-r['SWORD_1'])@M.T+grip
  # The slit is in the forward upper-half of the helmet, not its whole bounding box.
  hc=r['point']('helmet',.49,.59)
  visor=(r['point']('helmet',.72,.60)-hc)@r['R'](lean*.64).T+head
  eye_distance=math.inf if not len(blade) else float(np.min(np.linalg.norm(blade-visor,axis=1)))
  vis.append(eye_distance)
  for key,pix in [('L',r['SWORD_1']),('R',r['SWORD_2'])]:
   actual=(pix-r['SWORD_1'])@M.T+grip
   touch.append(float(np.linalg.norm(arms[key][3]-actual)))
 metrics[name]={'walk_knee_mean':round(float(np.mean(D)),3),'walk_knee_max':round(float(np.max(D)),3),
  'visor_clearance_min':round(min(vis),3),'visor_proxy_intersection_frames':int(sum(x<8 for x in vis)),
  'max_hand_socket_displacement':round(max(touch),6)}
if metrics['after']['walk_knee_max']>13.51:raise SystemExit(metrics)
assert metrics['after']['walk_knee_mean']<metrics['before']['walk_knee_mean']
assert metrics['after']['max_hand_socket_displacement']<1e-6
for p in (new['SWORD_1'],new['SWORD_2']):
 rgb=new['I']['sword'].getpixel(tuple(p.astype(int)))
 assert rgb[3]>215 and rgb[0]>rgb[2] and rgb[0]<160,(p,rgb)
v=json.loads((d/'tune/render/report.json').read_text())
r=v['files']['savas']['rows'];z=0
for side in 'LR':
 for idx,(a,b) in enumerate(zip(r,r[1:])):
  if a['mode']==b['mode']=='walk' and a['foot'][side][0] and b['foot'][side][0]:
   # The two walk takes are mirrored. Exclude their join.
   if idx == 63:
    continue
   assert a['foot'][side][1]==b['foot'][side][1]
   assert a['foot'][side][2]==a['foot'][side][3] and b['foot'][side][2]==b['foot'][side][3]
   z+=1
metrics['verified_contact_pairs']=z
source1=Image.open(d/'tune/before.gif');source2=Image.open(d/'tune/render/M01_savas.gif')
assert source2.n_frames==218
q=Image.new('RGB',(864,692),(22,30,40))
for k,i in enumerate((7,24,38,116,124,132)):
 for j,a in enumerate((source1,source2)):
  a.seek(i);f=a.convert('RGB');q.paste(f.resize((288,173),Image.Resampling.LANCZOS),((k%3)*288,(k//3*2+j)*173))
q.save(d/'tune/render/Once_Sonra.jpg',quality=87)
(d/'tune/render/Tuning_Ozet.json').write_text(json.dumps(metrics,indent=2)+'\n')
print(json.dumps(metrics))
