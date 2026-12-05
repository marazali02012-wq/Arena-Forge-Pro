import bpy,sys,hashlib,json
from pathlib import Path
src,dst=sys.argv[-2:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=src)
sc=bpy.context.scene;arm=next(x for x in sc.objects if x.type=='ARMATURE')
bones='root hips chest head upperarm.l lowerarm.l wrist.l handslot.l upperarm.r lowerarm.r wrist.r handslot.r foot.l foot.r'.split()
A={}
for a in bpy.data.actions:
 n=a.name.split('|')[-1]
 if not any(x in n for x in ("2H_Attack_Stab","1H_Attack_Slice_Diagonal","1H_Attack_Slice_Horizontal")):continue
 arm.animation_data.action=a;l,h=map(int,a.frame_range)
 vals=[]
 for i in range(l,h+1):
  sc.frame_set(i);q=arm.evaluated_get(bpy.context.evaluated_depsgraph_get())
  row={k:[round(t,6) for t in q.matrix_world@q.pose.bones[k].head] for k in bones}
  for side in 'lr':
   mat=(q.matrix_world@q.pose.bones['handslot.'+side].matrix).to_3x3()
   row['basis.'+side]=[[round(t,6) for t in mat.col[n].normalized()] for n in range(3)]
  vals.append(row)
 A[n]={'first':l,'last':h,'values':vals}
assert A
Path(dst).write_text(json.dumps({'source':Path(src).name,'fps':sc.render.fps,'sha256':hashlib.sha256(Path(src).read_bytes()).hexdigest(),'actions':A},separators=(',',':'))+'\n')
