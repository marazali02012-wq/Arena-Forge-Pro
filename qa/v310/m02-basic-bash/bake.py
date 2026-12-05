"""Compact beveled shield-contact chips, original geometry and alpha strip."""
from pathlib import Path
import math,sys,numpy as np
D=Path(__file__).resolve().parent
N=74
PAL=[(.38,.49,.53),(.61,.66,.61),(.47,.53,.55)]
# Flat facets compressed into one physical shock rather than a sword curve.
def part(x,y,z,w,h,d,roll,tipping):
    q=[(-.55,-.41),(.39,-.51),(.52,-.17),(.37,.44),(-.37,.48),(-.56,.19)]
    v=np.array([[a*w,b*h,0] for a,b in q]+[[a*w*.78+tipping,b*h*.66,d] for a,b in q])
    c,s=math.cos(roll),math.sin(roll)
    v=v@np.array([[c,-s,0],[s,c,0],[0,0,1]]).T+[x,y,z]
    f=[tuple(range(5,-1,-1)),tuple(range(6,12))]
    f.extend((i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6))
    return v,f
def mesh(i):
    t=i/7
    for j,(x,y,z,w,h,d,r,vx,vy) in enumerate([
      (.08,.0,.0,.40,.46,.16,-.28,.14,-.02),(.33,-.24,.05,.24,.24,.13,.52,.36,-.15),
      (.34,.21,.10,.26,.22,.12,-.5,.43,.19),(-.08,-.27,.02,.16,.20,.10,.27,.10,-.18),
      (.14,.31,.02,.14,.16,.09,-.43,.30,.23)]):
        k=1-.53*t
        yield (*part(x+vx*t,y+vy*t,z+.08*math.sin(math.pi*t),w*k,h*k,d*k,r+t*(.28 if j%2 else -.34),.045),j%3)
def draw():
    from PIL import Image,ImageDraw
    atlas=Image.new('RGBA',(N*8,N))
    L=np.array([-.57,-.31,.76]);L/=np.linalg.norm(L)
    for i in range(8):
        hi=Image.new('RGBA',(N*3,N*3));d=ImageDraw.Draw(hi);faces=[]
        for vs,fs,k in mesh(i):
            for ids in fs:
                p=vs[list(ids)];n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n)
                if n[2]<-.04:continue
                l=max(0,np.dot(n,L))
                rgb=tuple(round(min(.98,c*(.61+.33*l)+.37*l**5)*255) for c in PAL[k])
                xy=[(3*(N*.39+(x+.20*z)*53),3*(N*.50+(y-.26*z)*53)) for x,y,z in p]
                faces.append((p[:,2].mean(),xy,(*rgb,round(244-205*(i/7)**2))))
        for _,q,rgb in sorted(faces,key=lambda r:r[0]):d.polygon(q,fill=rgb)
        atlas.paste(hi.resize((N,N),Image.Resampling.LANCZOS),(i*N,0))
    atlas.save(D/'bash.webp',quality=84,method=6)
def glb():
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    mats=[]
    for i,c in enumerate(PAL):
        m=bpy.data.materials.new('Shield facet '+str(i));m.diffuse_color=(*c,1);mats.append(m)
    for i,(vs,fs,k) in enumerate(mesh(1)):
        m=bpy.data.meshes.new('Shield chip '+str(i));m.from_pydata(vs.tolist(),[],fs);m.update();m.materials.append(mats[k]);bpy.context.collection.objects.link(bpy.data.objects.new(m.name,m))
    bpy.ops.export_scene.gltf(filepath=str(D/'bash.glb'),export_format='GLB')
if __name__=='__main__':glb() if '--glb' in sys.argv else draw()
