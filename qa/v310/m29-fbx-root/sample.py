import bpy,sys,json,hashlib
from pathlib import Path
src,dst=map(Path,sys.argv[-2:])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(src))
s=bpy.context.scene; arm=next(o for o in s.objects if o.type=='ARMATURE')
keys=('Back','Torso','Torso3','Neck1','Head','FF.L','FF.R','FFB.L','FFB.R')
out={}
for a in bpy.data.actions:
 n=a.name.split('|')[-1]
 if n not in ('Attack','Idle_2_HeadLow','Idle_HitReact_Left'):continue
 arm.animation_data.action=a;lo,hi=map(int,a.frame_range);rows=[]
 for f in range(lo,hi+1):
  s.frame_set(f);o=arm.evaluated_get(bpy.context.evaluated_depsgraph_get())
  rows.append({k:[round(v,6) for v in o.matrix_world@o.pose.bones[k].head] for k in keys})
 out[n]=dict(first=lo,last=hi,frames=rows)
dst.write_text(json.dumps(dict(sha256=hashlib.sha256(src.read_bytes()).hexdigest(),fps=s.render.fps,actions=out),separators=(',',':'))+'\n')
