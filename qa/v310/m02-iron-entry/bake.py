"""M02: two heavy bolted heel prints, real 3D parts cast to an 8-frame alpha atlas."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import math,sys,numpy as np
D=Path(__file__).resolve().parent
N=82
COL=[(.31,.43,.48),(.52,.61,.61),(.75,.77,.68),(.45,.40,.32)]
def part(x,y,z,l,w,h,a,seg=8):
    c,s=math.cos(a),math.sin(a)
    if seg==8:
        uv=[(-.48,-.23),(-.29,-.49),(.38,-.49),(.51,-.27),(.51,.25),(.28,.49),(-.37,.49),(-.5,.23)]
    else:uv=[(.48*math.cos(math.tau*j/seg),.48*math.sin(math.tau*j/seg)) for j in range(seg)]
    p=[]
    for i in [0,1]:
        k=1-i*.117
        for u,v in uv:
            u,v=u*l*k,v*w*k
            p.append([x+c*u-s*v,y+s*u+c*v,z+h*i])
    faces=[tuple(range(seg-1,-1,-1)),tuple(range(seg,2*seg))]
    faces.extend((i,(i+1)%seg,(i+1)%seg+seg,i+seg) for i in range(seg))
    return np.array(p),faces
def scene(i):
    t=i/7;slam=math.sin(math.pi*min(t/.46,1))*.13
    for j,(x,y,a) in enumerate([(-.38,.1,-.23),(.34,-.17,.17)]):
        z=max(0,(1-t)*.23-slam)-.10*t*t
        yield (*part(x,y,z,.63,.38,.15,a),0)
        yield (*part(x+.02,y-.014,z+.145,.53,.30,.04,a),1)
        for u in (-.15,.18):
            yield (*part(x+u,y+.055,z+.183,.09,.09,.055,a,6),2)
    for j,(x,y) in enumerate([(-.71,.24),(.64,.21),(-.55,-.26),(.76,-.35),(-.87,.04),(.84,.31),(.11,.45)]):
        k=1-.5*t;z=math.sin(math.pi*t)*(.07+.024*(j%3))
        yield (*part(x*(.75+.6*t),y*(.67+.39*t),z,.14*k,.10*k,.08*k,.19*j),3)
def sprite():
    S=3; atlas=Image.new('RGBA',(N*8,N))
    L=np.array([-.42,-.57,.72]);L/=np.linalg.norm(L)
    for i in range(8):
        t=i/7;sh=Image.new('RGBA',(N*S,N*S));d=ImageDraw.Draw(sh)
        d.ellipse((9*S,50*S,71*S,65*S),fill=(27,26,23,int(86*(1-t*t))))
        a=sh.filter(ImageFilter.GaussianBlur(1.55*S));d=ImageDraw.Draw(a)
        faces=[]
        for v,fs,pal in scene(i):
            for f in fs:
                v1=v[list(f)];n=np.cross(v1[1]-v1[0],v1[2]-v1[0]);n/=np.linalg.norm(n)
                if np.dot(n,[0,.65,.74])<-.05:continue
                lit=max(0,np.dot(n,L));rgb=tuple(round(255*min(.98,c*(.54+.46*lit)+.15*lit**6)) for c in COL[pal])
                faces.append((np.mean(v1[:,1]*.65+v1[:,2]*.74),[(S*(N*.5+42*(x+.20*y)),S*(N*.69+42*(.035*x-.46*y-.76*z))) for x,y,z in v1],(*rgb,round(245*(1-.95*t*t)))))
        for _,p,c in sorted(faces,key=lambda x:x[0]):d.polygon(p,fill=c)
        atlas.paste(a.resize((N,N),Image.Resampling.LANCZOS),(i*N,0))
    atlas.save(D/'iron-footprint.webp',quality=86,method=6)
def glb():
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    mats=[]
    for i,c in enumerate(COL):
        m=bpy.data.materials.new('Iron mark '+str(i));m.diffuse_color=(*c,1);mats.append(m)
    for j,(vs,fs,p) in enumerate(scene(1)):
        m=bpy.data.meshes.new('Heel '+str(j));m.from_pydata(vs.tolist(),[],fs);m.update()
        m.materials.append(mats[p]);bpy.context.collection.objects.link(bpy.data.objects.new(m.name,m))
    bpy.ops.export_scene.gltf(filepath=str(D/'iron-footprint.glb'),export_format='GLB')
if __name__=='__main__':glb() if '--glb' in sys.argv else sprite()
