import bpy, math, random, sys
from mathutils import Vector
from pathlib import Path
p=Path(sys.argv[-1]); p.mkdir(parents=True,exist_ok=True)
b=bpy; b.ops.wm.read_factory_settings(use_empty=True); s=b.context.scene
def mat(name,c,emit=0):
 m=b.data.materials.new(name); m.diffuse_color=(*c,1); m.use_nodes=True
 n=m.node_tree.nodes.get('Principled BSDF'); n.inputs['Base Color'].default_value=(*c,1); n.inputs['Roughness'].default_value=.8
 n.inputs['Emission Color'].default_value=(*c,1); n.inputs['Emission Strength'].default_value=emit
 return m
coal=[mat('Scoria',c) for c in [(.16,.037,.018),(.31,.064,.023),(.082,.020,.013),(.43,.116,.031)]]
fire=[mat('Magma',c,e) for c,e in [((.46,.025,.0015),.58),((.80,.075,.003),1.0),((1,.26,.012),1.43)]]
r=random.Random(31064); flames=[]
def rock(x,y,z,sx,sy,sz,m):
 b.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1,location=(x,y,z));o=b.context.object;o.scale=(sx,sy,sz);o.rotation_euler[2]=r.uniform(-math.pi,math.pi);o.data.materials.append(m);return o
# Jagged low black basalt banks anchor the embers to the rim. Open gaps prevent a flat outline.
for j in range(13):
 a=j*math.tau/13+.03; width=r.uniform(.18,.44)
 vs=[];fs=[]
 for k in range(7):
  t=k/6; an=a+(t-.5)*width
  inn=r.uniform(.66,.82)+.09*abs(2*t-1)
  out=r.uniform(.89,.97)
  vs.extend([(2*inn*math.cos(an),1.01*inn*math.sin(an),.052),(2*out*math.cos(an),1.01*out*math.sin(an),r.uniform(.066,.13)),(2*out*math.cos(an),1.01*out*math.sin(an),.001)])
  if k:
   o=3*k
   fs.extend([(o-3,o-2,o+1),(o-3,o+1,o),(o-2,o-1,o+2),(o-2,o+2,o+1)])
 mesh=b.data.meshes.new('Shattered strata');mesh.from_pydata(vs,[],fs);o=b.data.objects.new('Shattered strata',mesh);s.collection.objects.link(o);mesh.materials.append(coal[j%4])
for i in range(117):
 theta=r.uniform(0,math.tau); rr=(r.uniform(.10,.94) if i<74 else r.uniform(.72,.96)); x=2*rr*math.cos(theta); y=1.01*rr*math.sin(theta)
 w=r.uniform(.045,.19);rock(x,y,.015,w,w*r.uniform(.60,1.15),r.uniform(.035,.115),r.choice(coal))
for i in range(62):
 theta=r.uniform(0,math.tau); rr=r.uniform(.23,.94); x=2*rr*math.cos(theta); y=1.01*rr*math.sin(theta)
 w=r.uniform(.018,.085);j=r.choices(range(3),[4,4,2])[0];o=rock(x,y,.081,w,w*.62,r.uniform(.05,.16),fire[j]);flames.append((o,o.scale.copy(),r.uniform(0,math.tau),0))
for i in range(34):
 theta=r.uniform(0,math.tau);rr=r.uniform(.72,.98);x=2*rr*math.cos(theta);y=1.01*rr*math.sin(theta)
 w=r.uniform(.024,.055);o=rock(x,y,.15,w,w*.62,r.uniform(.07,.24),fire[i%3]);flames.append((o,o.scale.copy(),r.uniform(0,math.tau),1))
# Angular tongues, bent at the tip, rise from the rim rather than filling the walkers' silhouettes.
for i in range(18):
 an=i*math.tau/18+r.uniform(-.12,.12);x=1.92*math.cos(an);y=.97*math.sin(an)
 w=r.uniform(.034,.074);h=r.uniform(.14,.38);dx=.19*math.cos(an);dy=.19*math.sin(an)
 vs=[(-w,0,0),(0,-w,0),(w,0,0),(0,w,0),(dx*.3,dy*.3,h*.70),(-dx*.35,-dy*.35,h)]
 faces=[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(0,3,5),(3,2,5),(2,1,5),(1,0,5),(0,4,5),(2,5,4)]
 mesh=b.data.meshes.new('Bent flame');mesh.from_pydata(vs,[],faces);obj=b.data.objects.new('Bent flame',mesh);s.collection.objects.link(obj);obj.location=(x,y,.04);mesh.materials.append(fire[i%3]);flames.append((obj,obj.scale.copy(),r.uniform(0,math.tau),0))
for i in range(8):
 theta=r.uniform(0,math.tau);rr=r.uniform(.50,.84);o=rock(2*rr*math.cos(theta),1.01*rr*math.sin(theta),.20,.018,.018,.028,fire[2]);flames.append((o,o.scale.copy(),r.uniform(0,math.tau),2))
b.ops.object.camera_add(location=(0,-6,5.35));cam=b.context.object;cam.rotation_euler=(Vector((0,0,.24))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=4.46;s.camera=cam
def light(loc, power,size,c):
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler();o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.data.color=c
light((-2,-3,4),355,4,(1,.51,.21));light((3,1,2),318,4,(1,.20,.075))
s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=False
s.render.resolution_x=210;s.render.resolution_y=103;s.render.resolution_percentage=100;s.render.film_transparent=True
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard'
for i in range(8):
 q=i*math.tau/8
 for o,v,a,mode in flames:
  o.scale.z=v.z*(.60+.52*(1+math.sin(a+q))/2)
  if mode==2:
   o.location.z=.11+.38*((i/8+a/math.tau)%1)
   o.scale.z*=1.45
 s.render.filepath=str(p/f'{i:02}.png');b.ops.render.render(write_still=True)
