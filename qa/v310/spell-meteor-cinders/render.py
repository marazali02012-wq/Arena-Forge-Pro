# Parametric scorched meteor fragments; original Blender 3D meshes.
from mathutils import Vector
from pathlib import Path
import bpy,random,math,sys
o=Path(sys.argv[-1]) if '--' in sys.argv else Path('raw');o.mkdir(parents=True,exist_ok=True)
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.samples=20;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=4
s.render.resolution_x=96;s.render.resolution_y=76;s.render.resolution_percentage=100
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='AgX'
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(n,c,e):
 m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*c,1);p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=e
 p.inputs['Roughness'].default_value=.65;return m
mats=[mat('Charred iron',(.10,.023,.014),.12),mat('Crimson fracture',(.84,.035,.008),1.55),mat('Molten orange',(.99,.228,.021),4.8),mat('Ash ochre',(.24,.07,.022),.45)]
bpy.ops.object.camera_add(location=(2.8,-7.6,5.6))
cam=bpy.context.object;s.camera=cam;cam.rotation_euler=(Vector((0,0,.50))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=2.45
bpy.ops.object.light_add(type='AREA',location=(-.2,-3,4));bpy.context.object.data.energy=190
rng=random.Random(310937);rocks=[(rng.uniform(-.61,.50),rng.uniform(-.31,.31),rng.uniform(.075,.205),rng.random()) for _ in range(18)]
for frame in range(10):
 q=frame/10;objs=[]
 for i,(x,y,r,e) in enumerate(rocks):
  t=(q+e)%1
  z=.05+.94*t if i>=6 else .065+.075*math.sin(math.tau*q+e*6)**2
  k=r*(1-.66*t) if i>=6 else r*(.89+.14*math.sin(math.tau*q+e*6))
  bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=k,location=(x+(.35*t if i>=6 else 0),y+.08*math.sin(math.tau*q+e*5),z))
  ob=bpy.context.object;objs.append(ob);ob.scale=(1.38,.69,.74 if i<6 else 1.15)
  ob.rotation_euler=(e*7+t*4,e*3+q*math.tau,e*5+t*7)
  for mat in mats:ob.data.materials.append(mat)
  for p in ob.data.polygons:
   a=(p.index*11+i*13)%17;p.material_index=2 if a in (3,5,9) else 1 if a in (8,11,15) else 3 if a>13 else 0
 s.render.filepath=str(o/f'{frame:02}.png');bpy.ops.render.render(write_still=True)
 for ob in objs:
  m=ob.data;bpy.data.objects.remove(ob,do_unlink=True);bpy.data.meshes.remove(m)
