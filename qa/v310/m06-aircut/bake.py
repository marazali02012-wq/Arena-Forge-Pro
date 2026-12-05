"""Original moving pressure fins, normals projected into an RGBA gameplay atlas."""
from pathlib import Path
import math,sys
import numpy as np
D=Path(__file__).resolve().parent
N=68
P=[np.array((.58,.83,1)),np.array((.32,.56,.82)),np.array((.80,.94,1))]
def fin(a,length,width,depth,x,y,z,bend):
    n=12; v=[]
    co,si=math.cos(a),math.sin(a)
    for i in range(n+1):
        t=i/n
        mx=(t-.48)*length
        my=bend*(t*t-.28)
        w=width*(.04+math.sin(math.pi*t)**.63)
        for j in range(5):
            q=j*math.tau/5
            yy=my+math.cos(q)*w
            v.append((co*mx-si*yy+x,si*mx+co*yy+y,z+depth*math.sin(q)*(.14+.86*math.sin(math.pi*t))))
    f=[tuple(range(4,-1,-1)),tuple(range(n*5,(n+1)*5))]
    f.extend((i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j) for i in range(n) for j in range(5))
    return np.array(v),f
def mesh(i):
    t=i/7
    for j,(x,y,z,a,l,w,d,b,vx,vy) in enumerate([
      (.055,-.02,.10,.50,.90,.088,.100,.23,.28,.24),(.03,-.27,.00,.46,.57,.056,.054,.19,.37,.15),
      (-.12,.18,.16,.38,.48,.061,.085,.12,.20,.33),(.33,.25,.04,.40,.28,.040,.045,.10,.32,.31)]):
        k=1-.33*t
        yield (*fin(a+t*.36,l*k,w*k,d*k,x+vx*t,y+vy*t,z,b),j%3)
def atlas():
    from PIL import Image, ImageDraw
    art=Image.new('RGBA',(N*8,N));L=np.array((-.35,-.55,.81));L/=np.linalg.norm(L)
    for i,alpha in enumerate((255,245,216,183,128,81,37,8)):
        tile=Image.new('RGBA',(N*3,N*3)); draw=ImageDraw.Draw(tile); faces=[]
        for vs,fs,k in mesh(i):
            for f in fs:
                s=vs[list(f)]; n=np.cross(s[1]-s[0],s[2]-s[0]);n/=np.linalg.norm(n)
                if n[2]<-.03:continue
                lam=max(0,n@L)
                rgb=tuple(round(255*min(1,c*(.40+lam*.59)+.32*lam**5)) for c in P[k])
                xy=[(3*(N*.43+(x+.18*z)*41),3*(N*.48+(y-.27*z)*37)) for x,y,z in s]
                faces.append((float(s[:,2].mean()),xy,(*rgb,alpha)))
        for _,xy,c in sorted(faces,key=lambda f:f[0]):draw.polygon(xy,fill=c)
        art.paste(tile.resize((N,N),Image.Resampling.LANCZOS),(i*N,0))
    art.save(D/'aircut.webp',quality=87,method=6)
def glb():
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    mats=[]
    for k,c in enumerate(P):
        m=bpy.data.materials.new('Pressure fin '+str(k));m.diffuse_color=(*c,1);mats.append(m)
    for i,(v,f,k) in enumerate(mesh(0)):
        name='Aircut fin '+str(i)
        m=bpy.data.meshes.new(name);m.from_pydata(v.tolist(),[],f);m.update();m.materials.append(mats[k]);bpy.context.collection.objects.link(bpy.data.objects.new(name,m))
    bpy.ops.export_scene.gltf(filepath=str(D/'aircut.glb'),export_format='GLB')
if __name__=='__main__':glb() if '--glb' in sys.argv else atlas()
