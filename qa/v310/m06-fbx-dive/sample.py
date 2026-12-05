import bpy,sys,json,hashlib
from pathlib import Path
src,dst=sys.argv[-2:]
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=src)
s=bpy.context.scene;a=next(x for x in s.objects if x.type=='ARMATURE')
keys='Root Torso Neck Head Head_end Wing1.L Wing3.L Wing4.L_end Wing1.R Wing3.R Wing4.R_end Body1 Body1_end'.split()
out={}
for x in bpy.data.actions:
 name=x.name.rsplit('|',1)[-1]
 if name not in ('Flying_Idle','Fast_Flying','Headbutt','Punch'):continue
 a.animation_data.action=x;start,end=map(int,x.frame_range);data=[]
 for i in range(start,end+1):
  s.frame_set(i);r=a.evaluated_get(bpy.context.evaluated_depsgraph_get())
  data.append({k:[round(v,6) for v in r.matrix_world@r.pose.bones[k].head] for k in keys})
 out[name]={'first':start,'last':end,'p':data}
assert len(out)==4
Path(dst).write_text(json.dumps({'model':Path(src).name,'fps':s.render.fps,'sha256':hashlib.sha256(Path(src).read_bytes()).hexdigest(),'actions':out},separators=(',',':'))+'\n')
