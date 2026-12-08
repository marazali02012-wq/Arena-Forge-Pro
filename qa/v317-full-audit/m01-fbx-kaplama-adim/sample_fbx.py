import bpy,json,sys,hashlib
from pathlib import Path
src,out=map(Path,sys.argv[sys.argv.index('--')+1:])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(src.resolve()))
rig=next(o for o in bpy.data.objects if o.type=='ARMATURE')
scene=bpy.context.scene
rig.animation_data_create()
bone_names=['Head','pelvis','spine_03','upperarm_l','lowerarm_l','hand_l','upperarm_r','lowerarm_r','hand_r','thigh_l','calf_l','foot_l','ball_l','ball_leaf_l','thigh_r','calf_r','foot_r','ball_r','ball_leaf_r']
r={'bones':len(rig.pose.bones),'sha':hashlib.sha256(src.read_bytes()).hexdigest(),'clips':{}}
for clip in ['Sword_Idle','Walk_Loop','Sword_Attack_Standing','Jump_Start','Jump_Land']:
 action=next(a for a in bpy.data.actions if a.name.rsplit('|',1)[-1]==clip)
 rig.animation_data.action=action
 lo,hi=[int(v) for v in action.frame_range]
 poses=[]
 for f in range(lo,hi+1):
  scene.frame_set(f);bpy.context.view_layer.update()
  poses.append({k:[round(v,7) for v in rig.matrix_world@rig.pose.bones[k].head] for k in bone_names})
 r['clips'][clip]=poses
out.write_text(json.dumps(r,separators=(',',':')))
print('SAMPLES',r['bones'],[(k,len(v)) for k,v in r['clips'].items()])
