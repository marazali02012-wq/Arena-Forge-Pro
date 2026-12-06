# Blender 4.3+; original volumetric curl meshes, not borrowed sprite art.
import sys
from pathlib import Path
OUT=Path(sys.argv[-1]) if '--' in sys.argv else Path('raw'); OUT.mkdir(parents=True,exist_ok=True)
import bpy, math, random
from mathutils import Vector
S=bpy.context.scene
S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=False
S.render.threads_mode='FIXED';S.render.threads=4
S.render.resolution_x=96; S.render.resolution_y=80; S.render.resolution_percentage=100
S.render.film_transparent=True; S.render.image_settings.color_mode='RGBA'; S.view_settings.view_transform='AgX'
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def mat(n,c,glow):
 m=bpy.data.materials.new(n);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1)
 p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=glow
 p.inputs['Roughness'].default_value=.63
 return m
mats=[mat('Sintered red coal',(.31,.023,.006),.55),mat('Rising copper flame',(.92,.081,.004),2.2),mat('Amber core',(1,.39,.026),4.1),mat('Warm white fleck',(1,.66,.22),3.6)]
bpy.ops.object.camera_add(location=(3.2,-7.6,5.3))
cam=bpy.context.object;S.camera=cam;cam.rotation_euler=(Vector((0,0,.62))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=3.05
bpy.ops.object.light_add(type='AREA',location=(0,-3,4));bpy.context.object.data.energy=150
def tongue(x,y,h,w,phase):
 vs=[]; faces=[]; band=[]
 for i in range(11):
  t=i/10
  cx=x+(math.sin(phase+t*4)*.26-.13)*t+.24*t*t
  cy=y+.15*math.sin(phase+t*3)*t
  r=w*(.04+(1-t)**1.1*(.72+.28*math.sin(phase+t*7)))*min(1,.65+t*4)
  for j in range(8):
   a=j*math.tau/8;vs.append((cx+r*math.cos(a),cy+.57*r*math.sin(a),.04+h*t))
  if i:
   for j in range(8):
    faces.append(((i-1)*8+j,(i-1)*8+(j+1)%8,i*8+(j+1)%8,i*8+j))
    band.append(2 if t<.39 and j not in [2,3] else 1 if t<.82 else 0)
 me=bpy.data.meshes.new('curved flame');me.from_pydata(vs,[],faces);me.update()
 o=bpy.data.objects.new('curved flame',me);S.collection.objects.link(o)
 for m in mats:me.materials.append(m)
 for p,k in zip(me.polygons,band):p.use_smooth=True;p.material_index=k
 return o
def coal(x,y,z,r,i):
 bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=r,location=(x,y,z))
 o=bpy.context.object;o.scale=(1.15,.75,.68);o.rotation_euler=(i*.7,i*.42,i*.91)
 o.data.materials.append(mats[0]);o.data.materials.append(mats[3])
 for p in o.data.polygons:p.material_index=int((p.index+i*7)%7==0)
 return o
rng=random.Random(310426); seeds=[(rng.uniform(-.65,.48),rng.uniform(-.27,.33),rng.random()) for _ in range(14)]
for f in range(10):
 p=f*math.tau/10
 objects=[tongue(x,y,h*(.89+.16*math.sin(p+j*2.3)),w,p+j*2.03)
 for j,(x,y,h,w) in enumerate([(-.42,.04,1.22,.29),(-.07,.09,.95,.26),(.30,.15,.72,.21),(-.27,-.16,.73,.24),(.19,-.19,.64,.18)])]
 for i,(x,y,o) in enumerate(seeds):
  t=(f/10+o)%1
  objects.append(coal(x+t*.28,y+t*.12,.12+1.58*t,(.065+.042*o)*(1-.73*t),i+f))
 S.render.filepath=str(OUT/f'{f:02}.png');bpy.ops.render.render(write_still=True)
 for obj in objects:
  me=obj.data;bpy.data.objects.remove(obj,do_unlink=True);bpy.data.meshes.remove(me)
