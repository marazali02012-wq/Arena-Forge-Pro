# Original 3D art, Blender 4.3.2/Cycles. No external textures or meshes.
import bpy,math,random,sys
from pathlib import Path
from mathutils import Vector
O=Path(sys.argv[-1]) if '--' in sys.argv else Path('raw');O.mkdir(parents=True,exist_ok=True)
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.samples=20;s.cycles.use_denoising=False
s.render.threads_mode='FIXED';s.render.threads=4
s.render.resolution_x=96;s.render.resolution_y=70;s.render.resolution_percentage=100
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='AgX'
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,c,emit):
 m=bpy.data.materials.new(name);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*c,1);p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=emit
 p.inputs['Roughness'].default_value=.43;p.inputs['Metallic'].default_value=.25
 return m
char=mat('Charred basalt',(.055,.019,.105),.23);edge=mat('Violet curse fracture',(.32,.035,.85),2.7)
bright=mat('Lilac residual soul',(.55,.19,1),4.7);shadow=mat('Indigo reverse',(.12,.023,.39),.8)
bpy.ops.object.camera_add(location=(1.6,-7.7,5.2))
c=bpy.context.object;s.camera=c;c.rotation_euler=(Vector((0,0,.58))-c.location).to_track_quat('-Z','Y').to_euler();c.data.type='ORTHO';c.data.ortho_scale=2.8
bpy.ops.object.light_add(type='AREA',location=(-2,-3,4));bpy.context.object.data.energy=130
def mesh(n,vs,fs,materials,idx):
 m=bpy.data.meshes.new(n);m.from_pydata(vs,[],fs);m.update()
 o=bpy.data.objects.new(n,m);s.collection.objects.link(o)
 for a in materials:m.materials.append(a)
 for p,i in zip(m.polygons,idx):p.material_index=i
 return o
rng=random.Random(310809)
defs=[(rng.uniform(.08,.23),rng.random(),rng.uniform(.65,1.25),rng.random()*math.tau) for _ in range(11)]
def piece(r,st,h,rot,q,i):
 a=(q+st)*math.tau;t=(q*2+st)%1
 x=(.49+.19*t)*math.cos(a);y=.33*math.sin(a);z=.08+t*h
 k=r*(1-.69*t)
 v=[(-k,-.38*k,-.55*k),(.5*k,-.54*k,-.42*k),(.82*k,.22*k,.15*k),(-.33*k,.52*k,-.35*k),
    (-.21*k,-.22*k,1.16*k),(.32*k,.22*k,.48*k),(-.61*k,.16*k,.34*k)]
 fs=[(0,3,2,1),(0,1,4),(1,2,5,4),(2,3,6,5),(3,0,6),(0,4,6),(4,5,6)]
 o=mesh('Orbiting ash flake',v,fs,[char,edge,bright,shadow],[0,3,0,0,1,0,2 if i%3==0 else 1])
 o.location=(x,y,z);o.rotation_euler=(rot+t*3,rot*.3+t*6,rot+t*4)
 return o
def wisp(q,offset,z0):
 v=[];f=[];ids=[]
 for i in range(16):
  t=i/15; a=offset+t*2.35+q*math.tau
  rad=.57-.20*t;w=.092*math.sin(math.pi*t)**.88+.004
  x=rad*math.cos(a);y=.55*rad*math.sin(a);z=z0+t*.64+.07*math.sin(a*2)
  for r in range(4):
   p=r*math.tau/4
   v.append((x+w*math.cos(a)*math.cos(p),y+w*math.sin(a)*math.cos(p),z+.44*w*math.sin(p)))
  if i:
   for j in range(4):
    f.append(((i-1)*4+j,(i-1)*4+(j+1)%4,i*4+(j+1)%4,i*4+j));ids.append((1,2,3,0)[j] if i<12 else (3,1,3,0)[j])
 o=mesh('Open soul filament',v,f,[char,edge,bright,shadow],ids)
 for p in o.data.polygons:p.use_smooth=True
 return o
for f in range(10):
 q=f/10
 objs=[piece(*d,q,i) for i,d in enumerate(defs)]+[wisp(q,.18,.04),wisp(q,3.1,.11)]
 s.render.filepath=str(O/f'{f:02}.png');bpy.ops.render.render(write_still=True)
 for o in objs:
  m=o.data;bpy.data.objects.remove(o,do_unlink=True);bpy.data.meshes.remove(m)
