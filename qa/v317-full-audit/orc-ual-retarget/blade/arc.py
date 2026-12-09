from pathlib import Path
import math
from mathutils import Vector,Quaternion
from mathutils.bvhtree import BVHTree
exec(open(str(Path(__file__).with_name('stress.py'))).read().split('base=dump')[0])
sys.path.insert(0,str(Path(__file__).parent))
from readability_gate import check
D=bpy.context.view_layer.update
p=r.pose.bones;g=bpy.data.objects['Kilic_Kabza'];b=bpy.data.objects['Kilic_Agiz'];mark=bpy.data.objects['Grip.Left']
assert (r.matrix_world.translation.length < .001)
R=Vector((-.443,-.048,.498));L=Vector((.443,-.048,.498))
def aim(name,desired):
 q=p[name];dr=(q.tail-q.head).normalized()
 if desired.length<1e-8:return
 rot=dr.rotation_difference(desired.normalized());cur=q.matrix.to_quaternion()
 q.rotation_quaternion=q.rotation_quaternion@cur.inverted()@rot@cur;D()
def setRot(name,goal):
 q=p[name];cur=q.matrix.to_quaternion();q.rotation_quaternion=q.rotation_quaternion@cur.inverted()@goal;D()
def elbow(s,wt):
 u,l='UpperArm.'+s,'Forearm.'+s;start=p[u].head.copy()
 L,M=p[u].length,p[l].length;delta=wt-start;dl=delta.length; ax=delta.normalized()
 dist=max(abs(L-M)+.002,min(L+M-.003,dl))
 sign=-1 if s=='R' else 1
 pole=Vector((sign*.8,.04,-.53));pole-=ax*pole.dot(ax)
 if pole.length<1e-5:pole=Vector((sign,0,0))-ax*sign*ax.x
 d=(L*L-M*M+dist*dist)/(2*dist)
 k=start+ax*d+pole.normalized()*math.sqrt(max(0,L*L-d*d))
 aim(u,k-start);aim(l,start+ax*dist-p[l].head)
 z=(p['Hand.'+s].head-wt).length
 return z
source=bpy.data.actions['Ork_Strike']
a0,a1=map(round,source.frame_range)
state={}
rr={si:p['Hand.'+si].bone.matrix_local.to_quaternion() for si in ('L','R')}
offsets={si:h-p['Hand.'+si].bone.head_local for si,h in [('R',R),('L',L)]}
for f in range(a0,a1+1):
 frame('Ork_Strike',f)
 Q=p['Hand.R'].matrix.to_quaternion()@rr['R'].inverted()
 state[f]=([(q.location.copy(),q.rotation_quaternion.copy(),q.scale.copy()) for q in p],g.matrix_world.translation.copy(),Q)
base=maxima(calc('Ork_Strike'))
trials=[]
for deg in (-35,-45,-60,45):
 ac=bpy.data.actions.new('BladeArcTrial');r.animation_data.action=ac
 drifts=[];swings=[];collisions=[]
 for f,(pose,world,Q0) in state.items():
  s.frame_set(f)
  for q,(loc,rot,sc) in zip(p,pose):q.location=loc;q.rotation_quaternion=rot;q.scale=sc
  D()
  # Bell-shaped change around the real contact cells; starts and ends at the previous pose.
  lo,hi,center=8,28,19
  z=(f-lo)/(center-lo) if f<=center else (hi-f)/(hi-center)
  z=min(1,max(0,z)); z=z*z*(3-2*z)
  achieved=0; residual=0
  if z>0:
   for damping in (1,.9,.8,.7,.6,.45,.30,.15,0):
    for q,(loc,rot,sc) in zip(p,pose):q.location=loc;q.rotation_quaternion=rot;q.scale=sc
    D()
    yaw=Quaternion(Vector((0,0,1)),math.radians(deg)*z*damping)
    Q=yaw@Q0
    h=r.matrix_world.inverted()@world
    goals={'R':h-Q@offsets['R'],'L':h-Q@Vector((0,0,.064))-Q@offsets['L']}
    for si in ('R','L'):
     elbow(si,goals[si]);setRot('Hand.'+si,Q@rr[si])
    wanted=g.matrix_world@Vector((0,0,-.064))
    residual=max((mark.matrix_world.translation-wanted).length,(g.matrix_world.translation-world).length)
    # Reject changes that cannot be supported by both fixed-length arms.
    if residual<.0015:
     achieved=deg*z*damping
     break
   if abs(achieved)<1e-10:
    for q,(loc,rot,sc) in zip(p,pose):q.location=loc;q.rotation_quaternion=rot;q.scale=sc
    D();residual=(mark.matrix_world.translation-(g.matrix_world@Vector((0,0,-.064)))).length
  drifts.append(residual);swings.append(achieved)
  ds=bpy.context.evaluated_depsgraph_get();tree=BVHTree.FromObject(o,ds);inv=o.matrix_world.inverted()
  s0=min(v.co.z for v in b.data.vertices);s1=max(v.co.z for v in b.data.vertices)
  A=inv@(b.matrix_world@Vector((0,0,s0)));B=inv@(b.matrix_world@Vector((0,0,s1)))
  V=B-A
  if tree.ray_cast(A,V.normalized(),V.length)[0] is not None:collisions.append(f)
  for q in p:
   for prop in ('location','rotation_quaternion','scale'):q.keyframe_insert(prop,frame=f,group=q.name)
 source.name='Ork_Strike_Prior'
 ac.name='Ork_Strike';r.animation_data.action=ac
 score=check(r,o,s,b)
 v=maxima(calc('Ork_Strike'))
 x=dict(deg=deg,frames=score,grip=max(drifts),strain=v,blade_body_center_hits=collisions,yaw_at_20=swings[20-a0])
 print(deg,round(score[4]['estimated_visible_px'],2),x['grip'],v,collisions,flush=True)
 trials.append(x);ac.name='Arc_'+str(deg);source.name='Ork_Strike'
good=[t for t in trials if t['frames'][4]['estimated_visible_px']>=30 and t['frames'][4]['side']<-.10 and t['grip']<.0015 and not t['blade_body_center_hits'] and t['strain']['p99']<=base['p99']*1.05 and t['strain']['double']<=base['double']*1.1]
best=max(good,key=lambda t:t['frames'][4]['estimated_visible_px']) if good else None
if best:
 source.name='Ork_Strike_Prior';ac=bpy.data.actions['Arc_'+str(best['deg'])];ac.name='Ork_Strike';ac.use_fake_user=True
 r.animation_data.action=bpy.data.actions['Ork_Idle'];s.frame_set(1)
 bpy.ops.wm.save_as_mainfile(filepath=str(Path(out).with_name('blade.blend')))
Path(out).write_text(json.dumps(dict(base=base,trials=trials,best=best),indent=2)+'\n')
