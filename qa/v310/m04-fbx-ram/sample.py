import bpy,sys,json,hashlib
from pathlib import Path
src,dst=sys.argv[-2:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=src)
sc=bpy.context.scene
arm=next(o for o in sc.objects if o.type=='ARMATURE')
bones='Body Torso Torso3 Neck1 Neck3 Head Head_end FrontShoulder.L FrontUpperLeg.L FrontLowerLeg.L FrontLowerLeg.L_end BackUpperLeg.L BackLowerLeg.L BackLowerLeg.L_end'.split()
def xyz(v): return [round(float(x),6) for x in v]
def frame(i):
 sc.frame_set(i)
 dg=bpy.context.evaluated_depsgraph_get()
 a=arm.evaluated_get(dg)
 return {b:xyz(a.matrix_world@a.pose.bones[b].head) for b in bones}
out={}
for act in bpy.data.actions:
 if act.name.split('|')[-1].lower() in ['attack_headbutt','gallop_jump','jump_toidle','idle']:
  arm.animation_data.action=act
  f0,f1=map(int,act.frame_range)
  out[act.name]={'range':[f0,f1], 'keyframes':[frame(i) for i in range(f0,f1+1)]}
assert len(out)==4
Path(dst).write_text(json.dumps({'source':Path(src).name,'sha256':hashlib.sha256(Path(src).read_bytes()).hexdigest(),'fps':sc.render.fps,'bones':bones,'actions':out},separators=(',',':'))+'\n')
print({k:v['range'] for k,v in out.items()},sc.render.fps)
