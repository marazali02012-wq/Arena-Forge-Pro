import bpy, json, hashlib
from pathlib import Path
out={}
for f, clips in [('UAL2_Standard.fbx',['Shield_OneShot','Shield_Dash']),('Rig_Medium_General.fbx',['Hit_B'])]:
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.ops.import_scene.fbx(filepath=str(Path(f).resolve()),use_anim=True)
 rig=next(x for x in bpy.data.objects if x.type=='ARMATURE')
 sc=bpy.context.scene; p=rig.pose.bones
 print(f,[x.name for x in p],flush=True)
 for n in clips:
  a=next(x for x in bpy.data.actions if x.name.rsplit('|',1)[-1]==n)
  rig.animation_data.action=a
  first,last=map(round,a.frame_range); rows=[]
  print(n,first,last,sc.render.fps/sc.render.fps_base,flush=True)
  for i in range(first,last+1):
   sc.frame_set(i);bpy.context.view_layer.update()
   rows.append({b.name:[round(v,5) for v in rig.matrix_world@b.head] for b in p})
  out[n]={'sha256':hashlib.file_digest(open(f,'rb'),'sha256').hexdigest(),'file':f,'first':first,'last':last,'frames':rows,'fps':sc.render.fps/sc.render.fps_base}
Path('source-m02.json').write_text(json.dumps(out,separators=(',',':')))
