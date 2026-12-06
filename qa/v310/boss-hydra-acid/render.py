"""Blender 4.3 Workbench transparent hand-authored acid droplets."""
import bpy, math, sys
from pathlib import Path
from mathutils import Vector
dst=Path(sys.argv[-1]).resolve(); dst.mkdir(exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
sc=bpy.context.scene
sc.render.engine='BLENDER_WORKBENCH'; sc.render.film_transparent=True
sc.render.resolution_x=80; sc.render.resolution_y=52; sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
d=sc.display.shading; d.light='STUDIO'; d.color_type='OBJECT'; d.show_shadows=False
d.show_cavity=True; d.cavity_type='BOTH'; d.show_specular_highlight=True
sc.view_settings.view_transform='Standard'
bpy.ops.object.camera_add(location=(0,-4.7,3.4)); cam=bpy.context.object
cam.rotation_euler=(Vector((0,0,.32))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'; cam.data.ortho_scale=2.35; sc.camera=cam
colors=[(.36,.77,.025,1),(.65,.93,.075,1),(.19,.57,.035,1),(.79,.92,.14,1),(.40,.74,.045,1)]
objs=[]
for i in range(5):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12)
 ob=bpy.context.object; ob.color=colors[i]
 for v in ob.data.vertices:
  z=v.co.z
  if z>0:
   v.co.x*=1-.58*z
   v.co.y*=1-.58*z
   v.co.z*=1+.32*z
 for p in ob.data.polygons: p.use_smooth=True
 objs.append(ob)
for f in range(10):
 for i,ob in enumerate(objs):
  q=((f+3*i)%10)/10
  ob.location=((-1)**i*(.18+i*.09+.12*q),(i-2)*.05,.09+q*(.59+i*.055))
  ob.rotation_euler.y=(-1)**i*(.25+.25*q)
  r=(.185 if i<2 else .105)*(.68+.32*math.sin(math.pi*q))
  ob.scale=(r*.74,r*.64,r*(1.82-.9*q))
 sc.render.filepath=str(dst/f'{f:02}.png'); bpy.ops.render.render(write_still=True)
