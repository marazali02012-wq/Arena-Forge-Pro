import bpy,json,hashlib,sys
from pathlib import Path
p,d=map(Path,sys.argv[-2:])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(p.resolve()),use_anim=True)
sc=bpy.context.scene; rig=next(x for x in bpy.data.objects if x.type=='ARMATURE')
a=next(a for a in bpy.data.actions if a.name.rsplit('|',1)[-1]=='Sword_Regular_C')
rig.animation_data.action=a;l,h=map(round,a.frame_range);out=[]
for f in range(l,h+1):
 sc.frame_set(f); b=rig.evaluated_get(bpy.context.evaluated_depsgraph_get())
 out.append({k:[round(t,7) for t in b.matrix_world@b.pose.bones[k].head] for k in ['pelvis','Head','spine_03','hand_l','hand_r','foot_l','foot_r']})
d.write_text(json.dumps(dict(sha=hashlib.sha256(p.read_bytes()).hexdigest(),fps=sc.render.fps/sc.render.fps_base,name='Sword_Regular_C',first=l,last=h,frames=out)))
