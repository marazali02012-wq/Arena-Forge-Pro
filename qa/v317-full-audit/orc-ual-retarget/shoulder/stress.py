import bpy,numpy as np,sys,json
from pathlib import Path
src,out=sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.open_mainfile(filepath=src)
o=bpy.data.objects['Ork_Renkli_Mesh'];r=bpy.data.objects['Ork_Rig'];s=bpy.context.scene
W=np.zeros((len(o.data.vertices),len(o.vertex_groups)))
for v in o.data.vertices:
 for g in v.groups:W[v.index,g.group]=g.weight
edges=np.array([tuple(e.vertices) for e in o.data.edges],dtype=np.int32)
rest=np.array([tuple(v.co) for v in o.data.vertices]); rl=np.linalg.norm(rest[edges[:,1]]-rest[edges[:,0]],axis=1)
labels=np.array([g.name for g in o.vertex_groups]); where=np.argmax(W,axis=1)
regions={'Clavicle.L','Clavicle.R','Chest','Neck','Spine','UpperArm.L','UpperArm.R'}
sel=np.flatnonzero(np.isin(labels[where],list(regions)))
def frame(clip,n):
 r.animation_data.action=bpy.data.actions[clip];s.frame_set(n);bpy.context.view_layer.update()
 ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());return np.array([tuple(v.co) for v in ev.data.vertices])
def calc(clip,stride=1):
 i=frame('Ork_Idle',1);il=np.linalg.norm(i[edges[:,1]]-i[edges[:,0]],axis=1);good=(rl>.001)&(il>.001)
 a=bpy.data.actions[clip]; a0,a1=map(round,a.frame_range); results=[]
 for f in range(a0,a1+1,stride):
  q=frame(clip,f); d=np.linalg.norm(q[edges[:,1]]-q[edges[:,0]],axis=1)
  scores=d[good]/il[good]
  results.append(dict(frame=f,p99=float(np.percentile(scores,99)),double=int((scores>2).sum()),ground=float(q[:,2].min())))
 return results
def maxima(rs):return dict(p99=max(x['p99'] for x in rs),double=max(x['double'] for x in rs))
def dump(mode,clips):return dict(mode=mode,selected=int(len(sel)),clips={clip:maxima(calc(clip)) for clip in clips})
clips=['Ork_Strike','Ork_Walk','Ork_Idle','Ork_Hurt','Ork_Block']
base=dump('baseline',clips)
Path(out).write_text(json.dumps(base,indent=2)+'\n')
print(json.dumps(base))
if '--red' in sys.argv:assert base['clips']['Ork_Strike']['p99']<2.75,'shoulder/chest deforms beyond trial gate'
