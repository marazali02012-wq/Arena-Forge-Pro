"""Real beveled 3D swept solids; export raster atlas or GLB via Blender."""
import sys, math, json
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
KEY_FILE=D.parent/'m01-fbx/m01-keys.json'
if not KEY_FILE.exists(): KEY_FILE=D.parent/'qa/v310/m01-fbx/m01-keys.json'
KEYS=json.loads(KEY_FILE.read_text())
N=96; FRAMES=8; CELLS=4; S=3

def solid(spec,points,taper,r=.075):
    """Triangular bevel faceting on a six-sided tube with real depth."""
    vs, faces=[],[]
    for i,p in enumerate(points):
        tangent=points[min(i+1,len(points)-1)]-points[max(0,i-1)]
        tangent=tangent/np.linalg.norm(tangent)
        u=np.cross(tangent,[0,0,1.]);u/=np.linalg.norm(u);v=np.cross(tangent,u)
        for j in range(6):
            t=j*math.tau/6
            vs.append(p+(math.cos(t)*u+math.sin(t)*v*.55)*max(.004,r*taper[i]))
    faces.append((tuple(range(5,-1,-1)),spec))
    for i in range(len(points)-1):
        for j in range(6):
            k=(j+1)%6
            faces.append(((i*6+j,i*6+k,(i+1)*6+k,(i+1)*6+j),spec))
    faces.append((tuple(range(len(vs)-6,len(vs))),spec))
    return np.array(vs),faces

PAL=[(0.18,.55,.74),(.33,.74,.83),(.56,.84,.91)]
BAKE={key: next(i for i,k in enumerate(KEYS[key]) if k[0]==0) for key in ('lead','echo')}

def model(key, frame):
    pose=KEYS[key]; i=BAKE[key]
    # FBX-mapped contact key and immediately preceding key. The pose supplies
    # direction; size and taper are stylized independently of the weapon mesh.
    old=pose[i-1][3]; now=pose[i][3]
    delta=(now-old+180)%360-180
    a=math.radians(now)
    span=math.copysign(math.radians(min(102,max(54,abs(delta)))),delta)
    ago=frame/(FRAMES-1)
    rad=.84 if key=='lead' else .63
    lift=.58 if key=='lead' else .92
    def pos(theta):
        return np.array([rad*(math.cos(theta)-math.cos(a)),rad*lift*(math.sin(theta)-math.sin(a)),(.28 if key=='lead' else -.38)*math.sin(theta-a)+.12*(math.cos(theta)-math.cos(a))])
    t=np.linspace(0,1,22)
    pts=[pos(a-span*(1-x)*(1-.36*ago)) for x in t]
    yield solid(0 if key=='lead' else 1,pts,[.09+.9*math.sin(math.pi*(.03+.91*x))**1.35 for x in t],(.101 if key=='lead' else .095)*(1-.55*ago))
    # Small solid chips move away from the hit. No dots or white screen flash.
    for j in range(5 if key=='lead' else 3):
        la=(-.85+j*.47) if key=='lead' else (-1.1+j*.61)
        direction=np.array([math.cos(la)*.88,math.sin(la),(-1)**j*.62])
        tip=direction*(.1+ago*(.47+j*.05));back=tip-direction*(.21-.06*ago)
        yield solid(2,[back,(back+tip)*.52,tip],[.13,.95,.09],.046*(1-.56*ago))

def glb(path):
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    for i,c in enumerate(PAL):
        m=bpy.data.materials.new('Forged blue '+str(i));m.diffuse_color=(*c,1)
    for idx,key in enumerate(('lead','echo')):
        for j,(vs,fs) in enumerate(model(key,1)):
            mesh=bpy.data.meshes.new(key+str(j));mesh.from_pydata([tuple(v) for v in vs],[],[f for f,_ in fs]);mesh.update()
            obj=bpy.data.objects.new(key+str(j),mesh);bpy.context.collection.objects.link(obj);obj.location.x=idx*2.8
            obj.data.materials.append(bpy.data.materials['Forged blue '+str(fs[0][1])])
    bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB')

def render():
    from PIL import Image,ImageDraw
    light=np.array([-.48,-.54,.75]);light/=np.linalg.norm(light)
    raster=Image.new('RGBA',(N*CELLS,N*4))
    for k,key in enumerate(('lead','echo')):
        for fr in range(FRAMES):
            raw=Image.new('RGBA',(N*S,N*S));dr=ImageDraw.Draw(raw)
            faces=[]
            for v,fs in model(key,fr):
                for ids,i in fs:
                    p=v[list(ids)]
                    n=np.cross(p[1]-p[0],p[2]-p[0]); n/=max(1.e-10,np.linalg.norm(n))
                    if n[2]<-.05: continue
                    lam=max(0.,np.dot(n,light)); glare=lam**4
                    rgb=tuple(int(255*min(.97,x*(.70+.25*lam)+.34*glare)) for x in PAL[i])
                    faces.append((np.mean(p[:,2]),[(S*(N/2+q[0]*45),S*(N/2+q[1]*45)) for q in p],(*rgb,240 if i==2 else 232)))
            for _,p,rgb in sorted(faces,key=lambda z:z[0]):dr.polygon(p,fill=rgb)
            frame=raw.resize((N,N),Image.Resampling.LANCZOS)
            raster.paste(frame,(fr%CELLS*N,(2*k+fr//CELLS)*N))
    raster.save(D/'sword3d.webp',quality=84,method=6)

if __name__=='__main__':
    if '--mesh' in sys.argv: glb(D/'sword3d.glb')
    else: render()
