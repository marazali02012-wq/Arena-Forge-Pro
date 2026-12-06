"""Original 3D copper-white impact fan for collateral hammer contact."""
import math,os,sys
import bpy as b
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
def mat(name,color,em,met=.05):
 m=b.data.materials.new(name);m.use_nodes=True
 n=m.node_tree.nodes.get('Principled BSDF')
 n.inputs['Base Color'].default_value=(*color,1)
 n.inputs['Roughness'].default_value=.27;n.inputs['Metallic'].default_value=met
 n.inputs['Emission Color'].default_value=(*color,1);n.inputs['Emission Strength'].default_value=em
 return m
white=mat('white hot core',(.81,.94,1),3.7)
blue=mat('teal electrical edge',(.04,.68,.92),1.2,.33)
brass=mat('burnished strike fragments',(1,.42,.10),.55,.65)
hot=mat('gold highlights',(1,.73,.28),2.3)
def take(name,verts,faces,m):
 mesh=b.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
 o=b.data.objects.new(name,mesh);b.context.collection.objects.link(o);o.data.materials.append(m);return o
def arc(name,points,r,m):
 c=b.data.curves.new(name,'CURVE');c.dimensions='3D';c.resolution_u=2;c.bevel_depth=r;c.bevel_resolution=2
 s=c.splines.new('POLY');s.points.add(len(points)-1)
 for p,x in zip(s.points,points):p.co=(*x,1)
 o=b.data.objects.new(name,c);b.context.collection.objects.link(o);o.data.materials.append(m);return o
ribs=[]
for k in range(5):
 a=(k-2)*.67;dx,dy=math.sin(a),math.cos(a)
 p=[(dx*t+side*math.cos(a),.7*dy*t+side*math.sin(a),z) for t,side,z in
    [(0,0,0),(.22,.005,.14),(.32,-.06,.21),(.48,.04,.30),(.57,-.03,.38),(1.0,.0,.57-k%2*.13)]]
 ribs.append(arc('ion outer',p,.045 if k==2 else .032,blue))
 ribs.append(arc('white path',p,.017 if k==2 else .011,white))
shards=[]
for i in range(11):
 a=(i-5)*.365; x=math.sin(a); y=math.cos(a)*.55
 o=take('faceted strike chip',[(0,0,.12),(.085,.035,-.06),(-.043,.06,-.045),(-.05,-.055,-.082),(.07,-.05,-.08),(.015,0,-.09)],
 [(0,1,2),(0,2,3),(0,3,4),(0,4,1),(1,5,2),(2,5,3),(3,5,4),(4,5,1)],hot if i%3 else brass)
 shards.append((o,x,y,i))
scene=b.context.scene
def look(o,at):o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add(location=(0,-5.6,3.3));cam=b.context.object;look(cam,(0,.23,.22));cam.data.type='ORTHO';cam.data.ortho_scale=2.38;scene.camera=cam
for pos,e,col in [((-3,-2,5),310,(.8,.91,1)),((2,3,3),350,(1,.60,.20))]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.color=col;o.data.size=3;look(o,(0,0,0))
scene.render.engine='CYCLES';scene.cycles.samples=14;scene.cycles.use_denoising=False;scene.render.film_transparent=True
scene.render.resolution_x=144;scene.render.resolution_y=120;scene.render.resolution_percentage=100
scene.render.image_settings.color_mode='RGBA';scene.render.threads_mode='FIXED';scene.render.threads=4
out=sys.argv[-1];os.makedirs(out,exist_ok=True)
for i in range(8):
 t=i/7; spread=.48+.73*math.sin(t*1.45)
 for j,o in enumerate(ribs):
  o.scale=(spread,spread,(.65+.28*math.sin(t*math.pi))*(1-.5*t))
  o.data.bevel_factor_end=max(.12,1-.51*t-(j%2)*.06*t)
  o.data.bevel_factor_start=max(0,.78*t-.13)
 for o,x,y,j in shards:
  r=.19+(.55+j%3*.16)*t;o.location=(x*r,y*r,.08+math.sin(math.pi*(t*.91+.02))*(.16+j%4*.07))
  s=(.55+j%3*.13)*(1-.59*t);o.scale=(s,s,s);o.rotation_euler=(j*.4+t*2,j*.8-t*3,j+t)
 scene.render.filepath=f'{out}/{i:02}.png';b.ops.render.render(write_still=True)
