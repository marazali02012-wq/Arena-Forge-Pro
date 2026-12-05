import bpy,sys,json,hashlib
from pathlib import Path
src,dst=map(Path,sys.argv[-2:])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(src))
sc=bpy.context.scene; arm=next(o for o in sc.objects if o.type=='ARMATURE')
bones={'hips':'Hips','chest':'Torso','left':'Middle1.L','right':'Middle1.R','footL':'Foot.L','footR':'Foot.R'}
data={}
for a in bpy.data.actions:
 name=a.name.split('|')[-1]
 if name not in ('Punch','Weapon','Jump_Land','Idle'):continue
 arm.animation_data.action=a;l,h=map(int,a.frame_range);rows=[]
 for i in range(l,h+1):
  sc.frame_set(i)
  q=arm.evaluated_get(bpy.context.evaluated_depsgraph_get())
  rows.append({k:[round(n,7) for n in q.matrix_world@q.pose.bones[b].head] for k,b in bones.items()})
 data[name]=rows
dst.write_text(json.dumps(dict(sha256=hashlib.sha256(src.read_bytes()).hexdigest(),fps=sc.render.fps,actions=data),separators=(',',':'))+'\n')
