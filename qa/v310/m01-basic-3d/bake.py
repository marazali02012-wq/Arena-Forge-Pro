"""M01 normal contact: real shaded beveled steel chips to 8-frame WebP and GLB."""
from pathlib import Path
import sys,math,numpy as np
D=Path(__file__).resolve().parent
C=((.44,.62,.74),(.30,.59,.68),(.73,.86,.90))
N=80

def shards(frame):
    t=frame/7
    for i,(x,y,z,dx,dy,dz,length,width) in enumerate([
      (-.12,.00,.03,.50,-.42,.20,.37,.080),
      (-.08,.01,.01,.75,-.13,-.12,.30,.058),
      (-.11,.03,.00,.55,.31,.26,.24,.062),
      (-.10,.00,.12,-.20,-.62,.13,.19,.052),
      (-.04,.04,.04,.78,.56,-.18,.14,.034),
      (-.07,.02,.00,-.15,.47,-.23,.15,.036),
      (-.11,.01,.04,.33,-.61,-.23,.12,.037)]):
        d=np.array([dx,dy,dz]);direction=d/np.linalg.norm(d)
        u=np.cross(direction,[0,0,1]);u/=np.linalg.norm(u);v=np.cross(direction,u)
        center=np.array([x,y,z])+d*(.16+t*.74)+np.array([0,.36*t*t,0])
        l=length*(1-.47*t);w=width*(1-.59*t)
        pts=[center-direction*l*.68]
        for j in range(5):
            a=j*math.tau/5+i*.26+t*.38
            pts.append(center+direction*l*.16+w*(math.cos(a)*u+math.sin(a)*v*.78))
        pts.append(center+direction*l*.65)
        verts=np.array(pts)
        faces=[]
        for j in range(5):
            a=1+j;b=1+(j+1)%5
            for ids in ((0,a,b),(6,b,a)):
                p=verts[list(ids)];n=np.cross(p[1]-p[0],p[2]-p[0])
                if np.dot(n,p.mean(0)-center)<0: ids=tuple(reversed(ids))
                faces.append(ids)
        yield verts,faces,i%3

def atlas():
    from PIL import Image,ImageDraw
    sheet=Image.new('RGBA',(8*N,N))
    L=np.array([-.32,-.64,.69]);L/=np.linalg.norm(L)
    for i in range(8):
        im=Image.new('RGBA',(N*3,N*3));d=ImageDraw.Draw(im); faces=[]
        for vs,fs,mat in shards(i):
            for ids in fs:
                a=vs[list(ids)]
                n=np.cross(a[1]-a[0],a[2]-a[0]); n/=np.linalg.norm(n)
                if n[2]<-.01:continue
                sun=max(0,np.dot(L,n)); glint=sun**7
                rgb=tuple(round(min(.98,c*(.56+.34*sun)+.43*glint)*255) for c in C[mat])
                f=[(3*(N*.40+(x+.20*z)*58),3*(N*.47+(y-.13*z)*58)) for x,y,z in a]
                faces.append((a[:,2].mean(),f,(*rgb,250)))
        for _,f,c in sorted(faces,key=lambda x:x[0]):d.polygon(f,fill=c)
        sheet.paste(im.resize((N,N),Image.Resampling.LANCZOS),(i*N,0))
    sheet.save(D/'steel-contact.webp',quality=87,method=6)

def glb():
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    mats=[]
    for i,c in enumerate(C):
        m=bpy.data.materials.new('Steel facet '+str(i));m.diffuse_color=(*c,1)
        mats.append(m)
    for i,(vs,fs,mat) in enumerate(shards(2)):
        m=bpy.data.meshes.new('Shard '+str(i));m.from_pydata(vs.tolist(),[],fs);m.update()
        ob=bpy.data.objects.new(m.name,m);bpy.context.collection.objects.link(ob);m.materials.append(mats[mat])
    bpy.ops.export_scene.gltf(filepath=str(D/'steel-contact.glb'),export_format='GLB')
if __name__=='__main__':
    glb() if '--glb' in sys.argv else atlas()
