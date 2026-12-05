"""Archer frost arrow, made from local faceted 3D geometry; raster tiles for mobile."""
from pathlib import Path
import math,sys,numpy as np
D=Path(__file__).resolve().parent
PALS=[(.27,.49,.48),(.37,.67,.85),(.70,.92,.94),(.44,.58,.31),(.26,.52,.61)]
def spindle(p,q,radii,pal):
    p,q=np.array(p),np.array(q)
    v=q-p;v/=np.linalg.norm(v)
    a=np.cross(v,np.array([0,0,1]));a/=np.linalg.norm(a);b=np.cross(v,a)
    pts=[]
    for i,d in enumerate(radii):
        c=p+(q-p)*(i/(len(radii)-1))
        pts.extend(c+d*(a*math.cos(j*math.tau/6)+b*.66*math.sin(j*math.tau/6)) for j in range(6))
    n=len(pts);faces=[tuple(range(5,-1,-1)),tuple(range(n-6,n))]
    faces.extend((k+j,k+(j+1)%6,k+(j+1)%6+6,k+j+6) for k in range(0,n-6,6) for j in range(6))
    return np.array(pts),faces,pal
def arrow():
    yield spindle([-1.36,0,0],[-.15,0,0],[.028,.041],0)
    yield spindle([-.37,0,0],[.37,0,0],[.045,.141,.004],1)
    yield spindle([-.32,-.019,.056],[.24,-.002,.016],[.006,.031,.002],2)
    for j in range(3):
        a=j*math.tau/3
        yield spindle([-1.18,.034*math.cos(a),.034*math.sin(a)],[-1.45,.14*math.cos(a),.14*math.sin(a)],[.012,.041,.005],3)
def burst(frame):
    t=frame/7
    for i,(x,y,z,r,l) in enumerate([(0,-.57,.25,.072,.52),(-.39,-.34,.21,.061,.39),(.42,-.35,.15,.067,.43),(-.70,.14,.1,.056,.33),(.65,.17,.17,.061,.36),(.28,.33,.09,.05,.29),(-.20,.42,.06,.045,.25)]):
        d=np.array([x,y,z]);d=d/np.linalg.norm(d)
        c=d*(.09+.49*t)+[0,.23*t*t,0]
        yield spindle(c-d*l*.27,c+d*l*(.76-.29*t),[.015,r*(1-t*.43),.004],i%2+1)
def render():
    from PIL import Image,ImageDraw,ImageFilter
    size=84;S=3
    atlas=Image.new('RGBA',(8*size,2*size));L=np.array([-.51,-.57,.65]);L/=np.linalg.norm(L)
    for row in range(2):
      for i in range(1 if row==0 else 8):
        im=Image.new('RGBA',(S*size,S*size));d=ImageDraw.Draw(im);faces=[]
        if not row:
          d.ellipse((S*9,S*39,S*65,S*44),fill=(68,168,206,115))
          im=im.filter(ImageFilter.GaussianBlur(1.3*S));d=ImageDraw.Draw(im)
        for vs,fs,idx in arrow() if not row else burst(i):
          for ids in fs:
            pts=vs[list(ids)];v=np.cross(pts[1]-pts[0],pts[2]-pts[0]);v/=np.linalg.norm(v)
            if v[2]<-.06:continue
            lum=max(0,np.dot(v,L)); rgb=tuple(round(255*min(.99,c*(.68+.40*lum)+.24*lum**7)) for c in PALS[idx])
            xy=[(S*(size*(.65 if not row else .50)+(x+.13*z)*(39 if not row else 44)),S*(size*.5+(y-.13*z)*44)) for x,y,z in pts]
            faces.append((pts[:,2].mean(),xy,(*rgb,round(249 if not row else 245*(1-.98*(i/7)**2)))))
        for _,xy,c in sorted(faces,key=lambda q:q[0]):d.polygon(xy,fill=c)
        atlas.paste(im.resize((size,size),Image.Resampling.LANCZOS),(i*size,row*size))
    atlas.save(D/'frost-arrow.webp',quality=90,method=6)
    atlas.crop((0,0,size,size)).save(D/'frost-flight.webp',quality=90,method=6)
def glb():
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    mats=[]
    for i,c in enumerate(PALS):
        m=bpy.data.materials.new('Frost detail '+str(i));m.diffuse_color=(*c,1);mats.append(m)
    for j,items in enumerate([arrow(),burst(2)]):
        for i,(v,f,k) in enumerate(items):
            m=bpy.data.meshes.new(('Arrow' if j==0 else 'FrostShard')+str(i));m.from_pydata(v.tolist(),[],f);m.update()
            ob=bpy.data.objects.new(m.name,m);ob.location.x=j*3;m.materials.append(mats[k]);bpy.context.collection.objects.link(ob)
    bpy.ops.export_scene.gltf(filepath=str(D/'frost-arrow.glb'),export_format='GLB')
if __name__=='__main__':glb() if '--glb' in sys.argv else render()
