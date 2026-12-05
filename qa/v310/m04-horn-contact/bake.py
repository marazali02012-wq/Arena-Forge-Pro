"""Original faceted horn-pressure contact; geometry shared by GLB and sprites."""
from pathlib import Path
import math, sys
import numpy as np
D=Path(__file__).resolve().parent
N=72
PALETTE=[(1,.59,.18),(1,.84,.43),(1,.42,.09)]
def horn(t, sign):
    rings=12; sides=6; verts=[]
    for k in range(rings+1):
        a=k/rings
        x=-.39+.95*a+.30*t
        y=sign*(.08+.42*a**1.8+.10*t*a)
        z=(.12 if sign==1 else -.12)+.10*math.sin(math.pi*a)
        w=(.019+.132*math.sin(math.pi*a)**.72)*(1-.32*t)
        for j in range(sides):
            b=(j+.5)*math.tau/sides
            verts.append((x,y+w*math.cos(b),z+w*.77*math.sin(b)))
    faces=[tuple(range(sides-1,-1,-1)),tuple(range(rings*sides,(rings+1)*sides))]
    faces.extend((k*sides+j,k*sides+(j+1)%sides,(k+1)*sides+(j+1)%sides,(k+1)*sides+j) for k in range(rings) for j in range(sides))
    return np.array(verts),faces
def spark(x,y,z,s):
    v=np.array([[-1.7,0,0],[0,-.44,0],[1,0,0],[0,.44,0],[0,0,.65],[0,0,-.45]])*s+[x,y,z]
    return v,[(j,(j+1)%4,4) for j in range(4)]+[((j+1)%4,j,5) for j in range(4)]
def mesh(i):
    t=i/6
    for sign in (-1,1):yield (*horn(t,sign),0 if sign==-1 else 1)
    for x,y,z,w in [(0,-.25,.22,.075),(.2,.21,.3,.076),(.49,.0,.06,.099),(.18,-.47,-.1,.058),(.51,.32,.06,.054)]:
        yield (*spark(x+(.32+x*.33)*t,y*(1+.55*t),z,.001+w*(1-.61*t)),2)
def draw():
    from PIL import Image, ImageDraw
    A=Image.new('RGBA',(N*7,N)); L=np.array([-.27,-.61,.75]);L/=np.linalg.norm(L)
    for i,opacity in enumerate([255,249,232,177,111,52,9]):
        I=Image.new('RGBA',(3*N,3*N)); P=ImageDraw.Draw(I); F=[]
        for vs,fs,k in mesh(i):
            for ids in fs:
                p=vs[list(ids)]; n=np.cross(p[1]-p[0],p[2]-p[0]); n/=np.linalg.norm(n)
                if n[2]<-.04:continue
                l=max(0,np.dot(n,L)); c=tuple(round(min(1,v*(.55+.40*l)+.39*l**5)*255) for v in PALETTE[k])
                xy=[(3*(N*.42+(x+.23*z)*37),3*(N*.51+(y-.3*z)*39)) for x,y,z in p]
                F.append((p[:,2].mean(),xy,(*c,opacity)))
        for z,xy,rgba in sorted(F,key=lambda f:f[0]):P.polygon(xy,fill=rgba)
        A.paste(I.resize((N,N),Image.Resampling.LANCZOS),(i*N,0))
    A.save(D/'horn-contact.webp',quality=86,method=6)
def glb():
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    mats=[]
    for k,c in enumerate(PALETTE):
        m=bpy.data.materials.new('Amber facet '+str(k));m.diffuse_color=(*c,1);mats.append(m)
    for i,(v,f,k) in enumerate(mesh(0)):
        name='Pressure horn '+str(i)
        m=bpy.data.meshes.new(name);m.from_pydata(v.tolist(),[],f);m.update();m.materials.append(mats[k]);bpy.context.collection.objects.link(bpy.data.objects.new(name,m))
    bpy.ops.export_scene.gltf(filepath=str(D/'horn-contact.glb'),export_format='GLB')
if __name__=='__main__':glb() if '--glb' in sys.argv else draw()
