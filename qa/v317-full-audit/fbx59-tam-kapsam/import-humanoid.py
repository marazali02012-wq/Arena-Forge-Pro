"""Read real CC0 FBX clips and preserve pelvis-relative joint samples. Not a renderer."""
import bpy,sys,json,math,hashlib
from pathlib import Path
assets,out=map(Path,sys.argv[sys.argv.index('--')+1:])
clips={'idle':'Idle_with_a_sword','walk':'Walk_forwards','run_reference':'Run_jog_forwards','attack':'Sword_slash','hurt':'Hit_to_the_chest','death_reference':'Death_fall_backwards'}
joints=['pelvis','spine_03','neck_01','Head']+[n+'_'+s for s in ('l','r') for n in ('upperarm','lowerarm','hand','thigh','calf','foot','ball')]
res={'provenance':'KinemIQ v1.0 CC0, Quaternius Universal skeleton','axis':'Blender world, units from source, pelvic center removed','clips':{}}
for k,stem in clips.items():
 f=assets/(stem+'.fbx')
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.ops.import_scene.fbx(filepath=str(f.resolve()),use_anim=True)
 rig,=tuple(o for o in bpy.context.scene.objects if o.type=='ARMATURE')
 assert all(rig.pose.bones.get(n) for n in joints)
 action=rig.animation_data.action
 assert action is not None
 sc=bpy.context.scene
 a,b=map(round,action.frame_range)
 assert b>a
 rows=[]
 for i in range(16):
  fr=a+round((b-a)*i/15);sc.frame_set(fr);bpy.context.view_layer.update()
  base=rig.matrix_world@rig.pose.bones['pelvis'].head
  row=[]
  for n in joints:
   v=rig.matrix_world@rig.pose.bones[n].head-base
   assert all(math.isfinite(x) for x in v)
   row.append([round(float(x),5) for x in v])
  rows.append(row)
 assert len({str(q) for q in rows})>=4,(k,action.name)
 res['clips'][k]=dict(fbx=f.name,sha256=hashlib.file_digest(f.open('rb'),'sha256').hexdigest(),action=action.name,bones=len(rig.data.bones),start=a,end=b,fps=sc.render.fps/sc.render.fps_base,poses=rows)
 print(k,action.name,len(rig.data.bones),a,b,flush=True)
res['joints']=joints
out.write_text(json.dumps(res,separators=(',',':'))+'\n')
