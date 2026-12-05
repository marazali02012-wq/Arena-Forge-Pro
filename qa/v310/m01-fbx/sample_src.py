import bpy,json,hashlib,math
from pathlib import Path
def run(f, names):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.ops.import_scene.fbx(filepath=str(Path(f).resolve()),use_anim=True)
 rig=next(x for x in bpy.data.objects if x.type=='ARMATURE')
 sc=bpy.context.scene
 fps=sc.render.fps/sc.render.fps_base
 p=rig.pose.bones
 print('names extra',[x.name for x in p if 'ik' in x.name or 'weapon' in x.name])
 out={}
 def sample(x):
  return [round(v,5) for v in x]
 for n in names:
  act=next(x for x in bpy.data.actions if x.name.rsplit('|',1)[-1]==n)
  rig.animation_data.action=act
  first,last=map(round,act.frame_range)
  frames=[]
  for i in range(first,last+1):
   sc.frame_set(i);bpy.context.view_layer.update()
   x={k:sample(rig.matrix_world@p[k].head) for k in ['pelvis','spine_03','Head','neck_01','hand_r','hand_l','upperarm_r','upperarm_l','lowerarm_r','lowerarm_l','thigh_r','thigh_l','foot_l','foot_r']}
   for k in ['index_01_r','index_01_l','middle_01_r','middle_01_l','ik_hand_gun','weapon_r','ik_hand_r','thumb_01_r']:
    if k in p:x[k]=sample(rig.matrix_world@p[k].head)
   frames.append(x)
  out[n]=dict(first=first,last=last,frames=frames)
 return dict(file=f,sha256=hashlib.file_digest(open(f,'rb'),'sha256').hexdigest(),fps=fps,actions=out)
if __name__=='__main__':
 src=[run('UAL2_Standard.fbx',['Sword_Regular_A','Sword_Regular_A_Rec','Sword_Regular_B','Sword_Regular_B_Rec']),run('UAL1_Standard.fbx',['Hit_Chest','Hit_Head','Sword_Attack'])]
 Path('source-frames.json').write_text(json.dumps(src,separators=(',',':')))
