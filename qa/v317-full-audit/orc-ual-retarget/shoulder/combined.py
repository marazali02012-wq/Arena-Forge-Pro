from pathlib import Path
exec(open(str(Path(__file__).with_name("stress.py"))).read().split("base=dump")[0])
from mathutils import Vector
import math
D=bpy.context.view_layer.update
p=r.pose.bones;g=bpy.data.objects['Kilic_Kabza'];mk=bpy.data.objects['Grip.Left']
srca=bpy.data.actions['Ork_Strike']; frame('Ork_Idle',1)
cn=('Clavicle.L','Clavicle.R');un=('UpperArm.L','UpperArm.R')
ref={n:p[n].rotation_quaternion.copy() for n in cn}
frames=list(range(round(srca.frame_range[0]),round(srca.frame_range[1])+1))
states={}
for f in frames:
 frame('Ork_Strike',f); states[f]=([(q.location.copy(),q.rotation_quaternion.copy(),q.scale.copy()) for q in p],{n:p[n].matrix.copy() for n in un},g.matrix_world.copy(),mk.matrix_world.copy())
base=dump('original',clips); rows=[]
a,b=edges.T; A=np.r_[a,b];B=np.r_[b,a]
dist=np.linalg.norm(rest[A]-rest[B],axis=1)
# Include exactly coincident UV seam vertices without touching disconnected props.
_,inv=np.unique(np.round(rest,6),axis=0,return_inverse=True)
seams=np.bincount(inv)
def smooth(k,blend):
 P=W.copy(); n=len(seams)
 for _ in range(k):
  s=np.zeros_like(P); np.add.at(s,A,P[B]);cnt=np.bincount(A,minlength=len(P))[:,None]
  ave=(s+P)/(1+cnt)
  weld=np.zeros((n,P.shape[1]));np.add.at(weld,inv,ave)
  ave=weld[inv]/seams[inv,None]
  P[sel]=P[sel]*(1-blend)+ave[sel]*blend
 P[P<.001]=0;P/=np.maximum(1e-9,P.sum(axis=1,keepdims=True))
 return P
groups=o.vertex_groups
def apply(P):
 for j,g in enumerate(groups):
  old=sel[W[sel,j]>0]
  if len(old):g.remove(old.tolist())
  inds=sel[P[sel,j]>0]
  for i in inds:
   g.add([int(i)],float(P[i,j]),'REPLACE')
def clean_apply(P):
 for g in groups:g.remove(sel.tolist())
 apply(P)

clean_apply(smooth(10,.60))
for scale in (.35,.45,.55):
 a=bpy.data.actions.new('Clavicle-test');r.animation_data.action=a
 drift=0.0; max_translation=0.0
 for f,(pose,arm,sword,hand) in states.items():
  s.frame_set(f)
  for q,(loc,rot,sc) in zip(p,pose):q.location=loc;q.rotation_quaternion=rot;q.scale=sc
  for n in cn:
   q=p[n];v=ref[n].rotation_difference(q.rotation_quaternion).angle
   angle=min(v,2*math.pi-v)
   weight=min(1,max(0,(angle-math.radians(14))/math.radians(42)))*scale
   q.rotation_quaternion=q.rotation_quaternion.slerp(ref[n],weight)
  D()
  for n in un:
   p[n].matrix=arm[n];D()
   max_translation=max(max_translation,p[n].location.length)
  drift=max(drift,(g.matrix_world.translation-sword.translation).length,(mk.matrix_world.translation-hand.translation).length)
  for q in p:
   for prop in ('location','rotation_quaternion','scale'):q.keyframe_insert(prop,frame=f,group=q.name)
 srca.name='Ork_Strike_Before'
 a.name='Ork_Strike'
 metric=maxima(calc('Ork_Strike'))
 rows.append(dict(scale=scale,metric=metric,grip_drift=drift,upper_arm_local_offset=max_translation))
 print(rows[-1],flush=True)
 a.name='clavicle_'+str(scale)
 srca.name='Ork_Strike'
 # Store alternatives in-memory with agreed source still under its old name.
good=[x for x in rows if x['metric']['p99']<2.75 and x['metric']['double']<.80*base['clips']['Ork_Strike']['double'] and x['grip_drift']<.001 and x['upper_arm_local_offset']<.09]
best=min(good,key=lambda x:x['metric']['p99']) if good else None
other={k:maxima(calc(k)) for k in clips if k!='Ork_Strike'}
if any(other[k]['p99']>base['clips'][k]['p99']*1.05 for k in other):best=None
if best:
 srca.name='Ork_Strike_OLD'
 a=bpy.data.actions['clavicle_'+str(best['scale'])];a.name='Ork_Strike';a.use_fake_user=True
 r.animation_data.action=bpy.data.actions['Ork_Idle'];s.frame_set(1)
 bpy.ops.wm.save_as_mainfile(filepath=str(Path(out).with_name('combined.blend')))
Path(out).write_text(json.dumps(dict(base=base,rows=rows,best=best,other=other),indent=2)+'\n')
