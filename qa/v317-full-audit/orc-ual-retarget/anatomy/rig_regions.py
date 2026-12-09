import json,sys,math
from pathlib import Path
import bpy, numpy as np
argv=sys.argv[sys.argv.index('--')+1:]
source=Path(argv[0]); dest=Path(argv[1])
bpy.ops.wm.read_factory_settings(use_empty=True)
if source.suffix.lower()=='.fbx':bpy.ops.import_scene.fbx(filepath=str(source))
else:bpy.ops.import_scene.gltf(filepath=str(source))
rig=next(x for x in bpy.context.scene.objects if x.type=='ARMATURE')
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']; hero=max(meshes,key=lambda x:len(x.data.polygons))
sc=bpy.context.scene;rig.animation_data_create()
for tr in rig.animation_data.nla_tracks:tr.mute=True
edges=np.array([tuple(e.vertices) for e in hero.data.edges]);rest=np.array([tuple(v.co) for v in hero.data.vertices])
rlen=np.linalg.norm(rest[edges[:,1]]-rest[edges[:,0]],axis=1)
keep=rlen>1e-5; g=0; actions={}
vertex_group=np.array([hero.vertex_groups[max(v.groups,key=lambda q:q.weight).group].name if v.groups else 'none' for v in hero.data.vertices])
o=next(x for x in bpy.data.actions if 'idle' in x.name.lower())
rig.animation_data.action=o
if hasattr(rig.animation_data,'action_slot') and len(o.slots)==1:rig.animation_data.action_slot=o.slots[0]
sc.frame_set(round(o.frame_range[0]));bpy.context.view_layer.update()
idle_e=hero.evaluated_get(bpy.context.evaluated_depsgraph_get())
idle=np.array([tuple(v.co) for v in idle_e.data.vertices]); idle_l=np.linalg.norm(idle[edges[:,1]]-idle[edges[:,0]],axis=1)
stable=(idle_l>.001)&(rlen>.001)
assert stable.sum()>1000

for ac in bpy.data.actions:
 if len(ac.fcurves)==0:continue
 rig.animation_data.action=ac
 if hasattr(rig.animation_data,'action_slot') and len(ac.slots)==1:rig.animation_data.action_slot=ac.slots[0]
 first,last=ac.frame_range
 frames=sorted(set(round(first+(last-first)*i/16) for i in range(17)))
 samples=[]
 for f in frames:
  sc.frame_set(f);bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
  eo=hero.evaluated_get(dg)
  coords=np.array([tuple(v.co) for v in eo.data.vertices]); world=np.array([tuple(eo.matrix_world@v.co) for v in eo.data.vertices])
  assert coords.shape==rest.shape and np.isfinite(coords).all()
  lens=np.linalg.norm(coords[edges[:,1]]-coords[edges[:,0]],axis=1)[keep]/rlen[keep]
  assert np.isfinite(lens).all()
  transforms=np.array([e for p in rig.pose.bones for vec in p.matrix for e in vec])
  assert np.isfinite(transforms).all()
  pose_l=np.linalg.norm(coords[edges[:,1]]-coords[edges[:,0]],axis=1)
  ratio=pose_l[stable]/idle_l[stable]; st=edges[stable][ratio>2]
  from collections import Counter
  deform=Counter(v for a,b in st for v in sorted(set((vertex_group[a],vertex_group[b]))))
  samples.append(dict(frame=f,idle_relative_p99=float(np.percentile(ratio,99)),edge_over_double_vs_idle=len(st),regions=deform,ground_min_z=float(world[:,2].min()),p99_stretch=float(np.percentile(lens,99)),max_stretch=float(lens.max()),single_edge_above_2x=int((lens>2).sum())))
  g+=1
 actions[ac.name]=samples
assert actions
dest.write_text(json.dumps(dict(model=source.name,rig=rig.name,bones=list(rig.pose.bones.keys()),meshes=[(o.name,len(o.data.polygons)) for o in meshes],samples=g,actions=actions),indent=2))
print(source.name,len(rig.data.bones),[(k,len(v),round(max(r['p99_stretch'] for r in v),3),round(max(r['ground_min_z'] for r in v),4)) for k,v in actions.items()])
