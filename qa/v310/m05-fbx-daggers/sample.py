import bpy,sys,hashlib,json
from pathlib import Path
from mathutils import Vector
src,dst=sys.argv[-2:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=src)
scene=bpy.context.scene
arm=next(x for x in scene.objects if x.type=='ARMATURE')
names=['hips','chest','head','upperarm.l','lowerarm.l','wrist.l','handslot.l','upperarm.r','lowerarm.r','wrist.r','handslot.r','foot.l','foot.r']
actions={}
for act in bpy.data.actions:
 name=act.name.split('|')[-1]
 if name not in ('Melee_Dualwield_Attack_Stab','Melee_Dualwield_Attack_Slice','Melee_Dualwield_Attack_Chop'):continue
 arm.animation_data.action=act
 a,b=map(int,act.frame_range)
 data=[]
 for i in range(a,b+1):
  scene.frame_set(i)
  r=arm.evaluated_get(bpy.context.evaluated_depsgraph_get())
  data.append({k:[round(v,6) for v in r.matrix_world@r.pose.bones[k].head] for k in names})
 actions[name]={'range':[a,b],'values':data}
assert len(actions)==3
q={'source':Path(src).name,'sha256':hashlib.sha256(Path(src).read_bytes()).hexdigest(),'fps':scene.render.fps,'actions':actions}
Path(dst).write_text(json.dumps(q,separators=(',',':'))+'\n')
