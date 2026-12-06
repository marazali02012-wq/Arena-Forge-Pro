import bpy,sys,json,hashlib
from pathlib import Path
src,dst=map(Path,sys.argv[-2:])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(src))
sc=bpy.context.scene;arm=next(x for x in sc.objects if x.type=='ARMATURE')
A={}
for a in bpy.data.actions:
 n=a.name.split('|')[-1]
 if n not in ('Spell_Simple_Enter','Spell_Simple_Shoot','Spell_Simple_Exit'):continue
 arm.animation_data.action=a;l,h=map(int,a.frame_range)
 vals=[]
 for i in range(l,h+1):
  sc.frame_set(i);q=arm.evaluated_get(bpy.context.evaluated_depsgraph_get())
  vals.append({k:[round(t,6) for t in q.matrix_world@q.pose.bones[k].head] for k in ('pelvis','hand_l','hand_r','upperarm_l','upperarm_r','foot_l','foot_r')})
 A[n]={'first':l,'last':h,'values':vals}
assert len(A)==3
dst.write_text(json.dumps({'source':src.name,'fps':sc.render.fps,'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'actions':A},separators=(',',':'))+'\n')
