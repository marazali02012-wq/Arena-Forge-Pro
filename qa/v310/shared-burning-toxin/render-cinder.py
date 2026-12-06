"""Blender Workbench, original looping flame mesh. Camera frontage -Y, Z up."""
import bpy, math
from mathutils import Vector
from pathlib import Path
b=bpy; b.ops.object.select_all(action='SELECT'); b.ops.object.delete(use_global=False)
s=b.context.scene;s.render.engine='BLENDER_WORKBENCH';s.render.film_transparent=True
s.render.resolution_x=64;s.render.resolution_y=80;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
s.view_settings.view_transform='Standard'; sh=s.display.shading
sh.light='STUDIO';sh.studiolight_rotate_z=.55;sh.color_type='MATERIAL';sh.show_shadows=False;sh.show_cavity=True;sh.cavity_type='BOTH'
sh.curvature_ridge_factor=1.28;sh.curvature_valley_factor=.65
b.ops.object.camera_add(location=(0,-8,2.4));cam=b.context.object
cam.rotation_euler=(Vector((0,0,1.04))-cam.location).to_track_quat('-Z','Y').to_euler()
s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=2.65
def mat(name,hex):
 m=b.data.materials.new(name);m.diffuse_color=tuple(((int(hex[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1,);return m
colors=[mat('smolder','941b0b'),mat('red-orange','ff4310'),mat('molten','ff931e'),mat('amber','ffcc50'),mat('hot-core','ffefae')]
def tongue(name,f,base,y,h,lean,warm,mids,w):
 ang=f*math.tau/10
 radii=[.12,.23,.24,.18,.13,.085,.041,.006]
 rr=[];faces=[]
 for j,rad in enumerate(radii):
  t=j/(len(radii)-1);cx=base+lean*t*t+w*.15*math.sin(ang+t*6)*t
  for k in range(10):
   a=k*math.tau/10
   rr.append((cx+w*rad*math.cos(a),y+w*.56*rad*math.sin(a)+.12*t*t, .18+h*t*(1+.10*math.sin(ang+base*5+t))))
 for j in range(7):
  for k in range(10):
   a=j*10+k;c=j*10+(k+1)%10;faces.append((a,c,c+10,a+10))
 faces.extend([tuple(range(9,-1,-1)),tuple(range(70,80))])
 mesh=b.data.meshes.new(name);mesh.from_pydata(rr,[],faces);mesh.update()
 o=b.data.objects.new(name,mesh);s.collection.objects.link(o)
 for m in colors:mesh.materials.append(m)
 for q in mesh.polygons:
  j=min(6,q.index//10);q.material_index=(warm if j<=1 else mids if j<=4 else max(0,mids-1));q.use_smooth=True
 return o
out=Path(__file__).parent/'render';out.mkdir(exist_ok=True)
for f in range(10):
 obs=[tongue('crescent',f,-.15,.10,1.88,.40,2,1,1.54),tongue('back wisplet',f+3,.18,.23,1.32,-.32,2,0,1.01),
      tongue('inner heart',f+1,-.14,-.13,1.23,.04,4,3,.91)]
 for k in range(2):
  a=(f/10+k*.44)%1
  b.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.048*(.6+.4*math.sin(math.pi*a)),location=(.22+a*.28+k*.1,.05,.78+a*1.28));o=b.context.object;o.data.materials.append(colors[3 if k else 2]);obs.append(o)
 s.render.filepath=str(out/f'{f:02}.png');b.ops.render.render(write_still=True)
 for o in obs:b.data.objects.remove(o,do_unlink=True)
