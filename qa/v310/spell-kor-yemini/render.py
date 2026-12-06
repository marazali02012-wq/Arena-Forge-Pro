"""Original Kor Yemini: extruded split bronze crest and animated internal gold flame."""
import math,os,sys
import bpy
from mathutils import Vector
b=bpy;b.ops.wm.read_factory_settings(use_empty=True)
def material(name,c,rough=.33,metal=0,em=0):
 m=b.data.materials.new(name);m.use_nodes=True
 n=m.node_tree.nodes.get('Principled BSDF')
 for k,v in [('Base Color',(*c,1)),('Roughness',rough),('Metallic',metal),('Emission Color',(*c,1)),('Emission Strength',em)]:
  n.inputs[k].default_value=v
 return m
bronze=material('dark tempered bronze',(.28,.082,.021),.32,.7)
gold=material('brushed pale gold',(.92,.45,.105),.32,.52,.17)
fire=material('molten inner folds',(1,.24,.025),.32,.08,1.3)
heart=material('ivory core',(1,.73,.28),.34,.03,2.5)
def loft(name,outline,depth,bevel,mat):
 # Convex leaf profiles, with an actual extrusion and bevel-lit sidewalls.
 n=len(outline)
 verts=[(x,y,z) for y in (-depth/2,depth/2) for x,z in outline]
 mesh=b.data.meshes.new(name)
 mesh.from_pydata(verts,[],[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
 mesh.update()
 o=b.data.objects.new(name,mesh);b.context.collection.objects.link(o);o.data.materials.append(mat)
 bv=o.modifiers.new('soft cast edges','BEVEL');bv.width=bevel;bv.segments=3
 return o
def gem(name,loc,scale,mat):
 b.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=loc)
 o=b.context.object;o.name=name;o.scale=scale;o.data.materials.append(mat)
 return o
for d in [-1,1]:
 loft('bronze upward wing',[(d*x,z) for x,z in [(0,-.62),(.41,-.45),(.69,-.03),(.80,.43),(.43,.25),(.19,-.00)]],.31,.045,bronze)
 o=loft('gold cast edge',[(d*x,z) for x,z in [(.08,-.47),(.42,-.34),(.67,.10),(.74,.37),(.49,.16),(.29,-.07)]],.13,.031,gold)
 o.location.y=-.18
base=gem('center pin',(0,-.18,-.48),(.21,.16,.16),gold)
a=loft('living flame outer',[(0,-.44),(.25,-.21),(.30,.08),(.22,.35),(.04,.79),(-.12,.44),(-.28,.14),(-.20,-.17)],.24,.067,fire)
a.location.y=-.10
c=loft('inner ember',[(0,-.33),(.12,-.17),(.16,.09),(.05,.48),(-.10,.22),(-.12,.00)],.11,.042,heart)
c.location.y=-.28
scene=b.context.scene
def look(o,at):o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add(location=(1.55,-6,2.32))
cam=b.context.object;look(cam,(0,0,.04));cam.data.type='ORTHO';cam.data.ortho_scale=2.22;scene.camera=cam
for pos,e,col,sz in [((-3,-4,5),420,(1,.88,.68),3),((3,1,4),310,(1,.31,.11),2.3),((0,-3,0),90,(.50,.63,1),1.7)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.color=col;o.data.shape='DISK';o.data.size=sz;look(o,(0,0,0))
scene.render.engine='CYCLES';scene.cycles.samples=12;scene.cycles.use_denoising=False
scene.render.resolution_x=144;scene.render.resolution_y=120;scene.render.resolution_percentage=100
scene.render.film_transparent=True;scene.render.image_settings.color_mode='RGBA';scene.render.threads_mode='FIXED';scene.render.threads=4
out=sys.argv[-1];os.makedirs(out,exist_ok=True)
for i in range(8):
 p=i*math.tau/8
 a.rotation_euler.y=.11*math.sin(p);a.scale.x=.94+.07*math.cos(p);a.scale.z=1+.075*math.sin(p)
 c.rotation_euler.y=.13*math.cos(p);c.scale.z=1+.09*math.sin(p+.5)
 c.location.z=.029*math.cos(p)
 scene.render.filepath=f'{out}/{i:02}.png';b.ops.render.render(write_still=True)
