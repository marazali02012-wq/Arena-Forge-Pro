"""Measure source Wolf animation after inventory.py. No rendering or A01 assets."""
from pathlib import Path
from mathutils import Vector
import json

exec(compile(Path(__file__).with_name('inventory.py').read_text(), 'inventory.py', 'exec'))
scene=bpy.context.scene
assert 1 <= scene.render.fps <= 120
pb=rig.pose.bones
joints={'fore_left':'FrontLowerLeg.L','fore_right':'FrontLowerLeg.R',
        'rear_left':'BackLowerLeg.L','rear_right':'BackLowerLeg.R',
        'head':'Head','tail':'Tail8'}
world=lambda v: rig.matrix_world @ v
def flat(v):
    v=Vector(v); v.z=0
    return v
rest=rig.data.bones
forward=flat(world(rest['Head'].head_local)-world(rest['Back'].head_local)).normalized()
up=Vector((0,0,1))
side=up.cross(forward)
scale=(world(rest['Head'].head_local)-world(rest['Back'].head_local)).length
assert scale>.01 and forward.length>.99
result={'scope':'Quaternius Wolf source only; no A01 atlas, footage, retargeting or approval',
        'source_sha256':summary['input_sha256'],'source_fps':scene.render.fps/scene.render.fps_base,
        'space':'position relative to Body, [forward, lateral, world-up] normalized by rest Head→Back distance',
        'joints':joints,'clips':{}}
for name in ('Idle','Walk','Attack','Gallop_Jump','Idle_HitReact_Left','Idle_HitReact_Right'):
    a=actions[name]
    rig.animation_data_create()
    rig.animation_data.action=a
    slots=[s for s in getattr(a,'slots',()) if s.target_id_type=='OBJECT']
    if slots:
        assert len(slots)==1,(name,len(slots))
        rig.animation_data.action_slot=slots[0]
    first,last=map(int,a.frame_range)
    rows=[]
    for f in range(first,last+1):
        scene.frame_set(f)
        bpy.context.view_layer.update()
        root=world(pb['Body'].head)
        pts={}
        for key,b in joints.items():
            rel=(world(pb[b].tail)-root)/scale
            pts[key]=[round(rel.dot(axis),5) for axis in (forward,side,up)]
        rows.append({'frame':f,'phase':round((f-first)/(last-first),5),'joints':pts})
    four=list(joints)[:4]
    changes={k:round(max(t['joints'][k][2] for t in rows)-min(t['joints'][k][2] for t in rows),5) for k in four}
    if name=='Walk': assert all(v>.03 for v in changes.values()),changes
    result['clips'][name]={'samples':rows,'paw_vertical_motion':changes}
print('WOLF_PHASE',json.dumps(result,ensure_ascii=False,separators=(',',':')))
