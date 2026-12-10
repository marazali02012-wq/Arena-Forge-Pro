import bpy, hashlib, json, sys
from pathlib import Path
src = Path(sys.argv[sys.argv.index('--') + 1])
data = src.read_bytes()
assert hashlib.sha256(data).hexdigest() == '91d5c31678fa291571f82abb029fde5c14fdd5932a1569c3afaa5e9602bebf94'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(src.absolute()), use_anim=True)
rigs = [o for o in bpy.context.scene.objects if o.type == 'ARMATURE']
assert len(rigs) == 1
rig = rigs[0]
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' and m.object == rig for m in o.modifiers)]
assert meshes and any(any(v.groups for v in m.data.vertices) for m in meshes)
actions = {a.name.split('|')[-1]:a for a in bpy.data.actions}
want={'Idle','Walk','Gallop','Attack','Death','Idle_HitReact_Left','Idle_HitReact_Right'}
assert want <= set(actions), list(actions)
def size(action):
    if hasattr(action,'fcurves'): return len(action.fcurves)
    return sum(len(b.fcurves) for l in action.layers for s in l.strips for b in s.channelbags)
summary = dict(blender=bpy.app.version_string,input_sha256=hashlib.sha256(data).hexdigest(),byte_count=len(data),rig=rig.name, meshes={m.name:len(m.data.vertices) for m in meshes}, bones={b.name:b.parent.name if b.parent else None for b in rig.data.bones}, clips={k:dict(frames=list(a.frame_range), channels=size(a)) for k,a in sorted(actions.items())})
assert len(actions)==12 and all(summary['clips'][k]['channels']>0 for k in want)
assert all(k in summary['bones'] for k in ('IKFrontLeg.L','IKFrontLeg.R','IKBackLeg.L','IKBackLeg.R','Head'))
assert not any('jaw' in k.lower() for k in summary['bones'])
print('WOLF_INVENTORY',json.dumps(summary,ensure_ascii=False,sort_keys=True))
