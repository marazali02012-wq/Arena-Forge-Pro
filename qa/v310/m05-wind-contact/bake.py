"""Faceted wind leaves: closed 3D mesh and oriented orthographic render."""
from pathlib import Path
import math,sys,numpy as np
D=Path(__file__).resolve().parent
N=76
PAL=(np.array([.31,.90,.84]),np.array([.57,.88,.95]),np.array([.25,.68,.68]))
def foil(center,w,h,d,a,j):
    x,y,z=center;c=math.cos(a);s=math.sin(a)
    v=np.array([[-w*.56,0,0],[-w*.16,-h*.45,0],[w*.5,h*.12,0],[0,h*.55,0],
                [-w*.12,h*.04,d],[w*.02,-h*.04,-d*.45]])
    v=v@np.array([[c,-s,0],[s,c,0],[0,0,1]]).T+[x,y,z]
    return v,[(i,(i+1)%4,4) for i in range(4)]+[((i+1)%4,i,5) for i in range(4)],j%3
def mesh(i):
    t=i/7
    for j,(x,y,z,w,h,d,a,vx,vy) in enumerate([
      (.10,-.32,.18,.46,.12,.079,-.43,.39,-.32),(.28,.02,.01,.52,.14,.08,-.27,.46,-.03),
      (.05,.28,.14,.36,.09,.06,-.49,.31,.23),(-.22,-.16,.05,.26,.073,.05,-.57,.20,-.18),
      (.41,-.26,.11,.25,.08,.05,-.55,.49,-.19),(.39,.24,.04,.18,.07,.05,-.33,.40,.24)]):
        k=1-.30*t
        yield foil((x+vx*t,y+vy*t,z),w*k,h*k,d*k,a+t*.27,j)
def bake():
    from PIL import Image,ImageDraw
    a=Image.new('RGBA',(N*8,N));L=np.array([-.18,-.58,.8]);L/=np.linalg.norm(L)
    for i,opacity in enumerate([255,249,221,184,138,94,53,11]):
        im=Image.new('RGBA',(N*3,N*3));d=ImageDraw.Draw(im);faces=[]
        for vs,fs,j in mesh(i):
            for ids in fs:
                p=vs[list(ids)];v=np.cross(p[1]-p[0],p[2]-p[0]);v/=np.linalg.norm(v)
                if v[2]<-.10:continue
                l=max(0,np.dot(v,L));col=tuple(int(min(1,k*(.49+.47*l)+.39*l**6)*255) for k in PAL[j])
                coords=[(3*(N*.465+(x+.24*z)*43),3*(N*.53+(y-.24*z)*43)) for x,y,z in p]
                faces.append((p[:,2].mean(),coords,(*col,opacity)))
        for _,xy,col in sorted(faces,key=lambda f:f[0]):d.polygon(xy,fill=col)
        a.paste(im.resize((N,N),Image.Resampling.LANCZOS),(N*i,0))
    a.save(D/'wind-contact.webp',method=6,quality=87)
def glb():
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    mats=[]
    for j,c in enumerate(PAL):
        m=bpy.data.materials.new('Wind foil '+str(j));m.diffuse_color=(*c,1);mats.append(m)
    for i,(v,f,j) in enumerate(mesh(0)):
        name='Wind facet '+str(i)
        m=bpy.data.meshes.new(name);m.from_pydata(v.tolist(),[],f);m.update();m.materials.append(mats[j]);bpy.context.collection.objects.link(bpy.data.objects.new(name,m))
    bpy.ops.export_scene.gltf(filepath=str(D/'wind-contact.glb'),export_format='GLB')
if __name__=='__main__':glb() if '--glb' in sys.argv else bake()
