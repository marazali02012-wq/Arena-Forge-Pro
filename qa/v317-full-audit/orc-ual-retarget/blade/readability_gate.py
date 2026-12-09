import json,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import bpy,sys
from pathlib import Path
CAM=Vector((1.42,-2.25,1.30))
CENTER=Vector((0,-.025,.44)); RAY=(CAM-CENTER).normalized()
right=RAY.cross(Vector((0,0,1))).normalized()*-1
def check(r,hero,s,b):
 act=r.animation_data.action
 a0,a1=act.frame_range
 low=min(v.co.z for v in b.data.vertices); high=max(v.co.z for v in b.data.vertices)
 out=[]
 for i in range(8):
  f=round(a0+(a1-a0)*i/8);s.frame_set(f);bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
  tree=BVHTree.FromObject(hero,dg);inv=hero.matrix_world.inverted();dr=(inv.to_3x3()@RAY).normalized()
  a=b.matrix_world@Vector((0,0,low));z=b.matrix_world@Vector((0,0,high))
  # Clip against the Ork's own body only, not its opponent or UI.
  k=0
  for j in range(24):
   v=a.lerp(z,(j+.5)/24)
   k+=tree.ray_cast(inv@v,dr,4)[0] is None
  v=z-a
  out.append(dict(atlas=i,frame=f,axis=list(v.normalized()),side=float(v.dot(right)),center_projected_px=(v-RAY*v.dot(RAY)).length*256/1.36,
            visible_samples=k,estimated_visible_px=(v-RAY*v.dot(RAY)).length*256/1.36*k/24))
 return out
if __name__=='__main__':
 src,out=sys.argv[sys.argv.index('--')+1:][:2]
 bpy.ops.wm.open_mainfile(filepath=src)
 b=bpy.data.objects['Kilic_Agiz'];h=bpy.data.objects['Ork_Renkli_Mesh'];r=bpy.data.objects['Ork_Rig'];s=bpy.context.scene
 r.animation_data.action=bpy.data.actions['Ork_Strike']
 rows=check(r,h,s,b);Path(out).write_text(json.dumps(rows,indent=2)+'\n')
 print([(x['atlas'],x['frame'],round(x['estimated_visible_px'],1),x['visible_samples'],[round(y,2) for y in x['axis']]) for x in rows])
 if '--red' in sys.argv:assert rows[4]['estimated_visible_px']>=30,'blade unreadable at hit cells'
