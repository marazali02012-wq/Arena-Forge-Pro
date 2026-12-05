"""Original broken-shale contact volume and baked orthographic alpha animation."""
from pathlib import Path
import math,sys,numpy as np
N=76;D=Path(__file__).resolve().parent
C=[np.array(c) for c in ((.68,.74,.65),(.83,.73,.52),(.46,.53,.45))]
def part(cx,cy,z,w,h,d,roll,skew):
    rim=[(-.56,-.27),(-.18,-.56),(.46,-.39),(.55,.06),(.29,.51),(-.39,.43)]
    q=np.array([(x*w,y*h,0) for x,y in rim]+[(x*w*.66+skew,y*h*.68,d) for x,y in rim])
    c,s=math.cos(roll),math.sin(roll);q=q@np.array([[c,-s,0],[s,c,0],[0,0,1]]).T+[cx,cy,z]
    f=[tuple(range(5,-1,-1)),tuple(range(6,12))];f.extend((i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6))
    return q,f
def mesh(i):
    t=i/7
    rows=[(.02,.03,.09,.46,.44,.24,.21,.18,-.03),(.17,-.20,.05,.27,.34,.14,-.49,.42,-.21),(.27,.21,.0,.32,.15,.14,-.45,.43,.16),(-.16,.21,.08,.19,.22,.11,.36,-.09,.17),(.02,-.31,.13,.21,.16,.09,.54,.14,-.26),(.45,-.06,.16,.13,.16,.08,.14,.40,-.14)]
    for j,(x,y,z,w,h,d,a,vx,vy) in enumerate(rows):
        k=1-.49*t
        yield (*part(x+vx*t,y+vy*t+.10*t*t,z+.06*t,w*k,h*k,d*k,a+(.71 if j%2 else -.59)*t,.05*k),j%3)
def atlas():
    from PIL import Image,ImageDraw
    A=Image.new('RGBA',(N*8,N));L=np.array([-.33,-.65,.78]);L/=np.linalg.norm(L)
    for i,alpha in enumerate((252,245,219,181,139,91,47,12)):
        I=Image.new('RGBA',(3*N,3*N));draw=ImageDraw.Draw(I);faces=[]
        for q,f,j in mesh(i):
            for ids in f:
                p=q[list(ids)];n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n)
                if n[2]<-.03:continue
                l=max(0,n@L);c=tuple(round(255*min(1,v*(.51+.48*l)+.37*l**8)) for v in C[j])
                pts=[(3*(N*.42+(x+.21*z)*48),3*(N*.53+(y-.35*z)*47)) for x,y,z in p];faces.append((p[:,2].mean(),pts,(*c,alpha)))
        for _,xy,r in sorted(faces,key=lambda o:o[0]):draw.polygon(xy,fill=r)
        A.paste(I.resize((N,N),Image.Resampling.LANCZOS),(N*i,0))
    A.save(D/'stone-contact.webp',quality=85,method=6)
def glb():
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    mats=[]
    for i,c in enumerate(C):
        m=bpy.data.materials.new('Shale layer '+str(i));m.diffuse_color=(*c,1);mats.append(m)
    for i,(v,f,j) in enumerate(mesh(0)):
        name='Stone chip '+str(i);m=bpy.data.meshes.new(name);m.from_pydata(v.tolist(),[],f);m.update();m.materials.append(mats[j]);bpy.context.collection.objects.link(bpy.data.objects.new(name,m))
    bpy.ops.export_scene.gltf(filepath=str(D/'stone-contact.glb'),export_format='GLB')
if __name__=='__main__':glb() if '--glb' in sys.argv else atlas()
