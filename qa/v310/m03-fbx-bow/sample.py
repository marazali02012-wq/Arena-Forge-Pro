"""Inspect the named creator's Single Animations/Shoot(2h)Bow.fbx in Blender, no game modification."""
import bpy,hashlib,json,sys
from pathlib import Path
p=Path(sys.argv[sys.argv.index('--')+1]).resolve()
sha=hashlib.sha256(p.read_bytes()).hexdigest()
assert sha=='b02f8ddb094da36c458b23cba89ab9c4ee796153c1e8bf2eb89ade22333a3184'
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=str(p),use_anim=True)
r=next(o for o in bpy.data.objects if o.type=='ARMATURE')
assert len(bpy.data.actions)==1
a=bpy.data.actions[0]; assert 'Shoot(2h)Bo' in a.name
r.animation_data.action=a
sc=bpy.context.scene
names=('Body','Head','armLeft','handSlotLeft','armRight','handSlotRight')
f0,f1=map(round,a.frame_range)
assert (f0,f1,sc.render.fps)==(1,31,30)
frames=[]
for i in range(f0,f1+1):
 sc.frame_set(i);bpy.context.view_layer.update()
 frames.append({b:[round(v,6)for v in r.matrix_world@r.pose.bones[b].head] for b in names})
Path('bow-samples.json').write_text(json.dumps({'sha256':sha,'action':a.name,'fps':sc.render.fps,'first':f0,'last':f1,'frames':frames},separators=(',',':'))+'\n')
