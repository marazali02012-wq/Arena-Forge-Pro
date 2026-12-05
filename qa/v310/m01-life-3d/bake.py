"""M1 grounded arrival and fall VFX; volumetric meshes plus software-lit sprites."""
from pathlib import Path
import numpy as np
import math,sys

ROOT=Path(__file__).resolve().parent
KINDS=('entry','death')
PALS={'entry':((.30,.51,.61),(.47,.64,.69),(.68,.75,.72)),
      'death':((.25,.33,.39),(.42,.48,.54),(.59,.61,.60))}

def rotz(a):
    c,s=math.cos(a),math.sin(a)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]])

def mesh(cx,cy,cz,l,w,h,a,wedge=.0):
    q=np.array([[-l*.74,-w*.32],[-l*.44,-w*.76],[l*.42,-w*.56],[l*.72,w*.12],[l*.35,w*.65],[-l*.49,w*.48]])
    vs=np.array([[x,y,-h*.44] for x,y in q]+[[x*.79,y*.78,h*(.46+wedge*x/l)] for x,y in q])
    vs=vs@rotz(a).T+[cx,cy,cz]
    faces=[tuple(range(5,-1,-1)),tuple(range(6,12))]
    for i in range(6):
        j=(i+1)%6
        faces.append((i,j,j+6,i+6))
    return vs,faces

def shapes(kind,frame):
    t=frame/7
    if kind=='entry':
        # Broken stone/steel foothold. No glowing ring or vertical beam.
        specs=[(-.61,.17,.29,.14,.12,-.6),(-.37,-.14,.39,.15,.16,.25),
               (-.02,.16,.34,.13,.12,-.32),(.28,-.09,.40,.15,.17,-.36),
               (.53,.15,.34,.14,.15,.27),(.08,-.29,.25,.12,.11,.36)]
        for i,(x,y,l,w,h,a) in enumerate(specs):
            u=max(0,min(1,t*1.35-i*.033+.07))
            lift=.12*math.sin(math.pi*min(1,u*1.9))+.08*(1-t)
            scale=(.67+.33*u)*(1-.22*t*t)
            yield (*mesh(x*(.88+.23*u),y,lift,l*scale,w*scale,h*(1-.57*t),a+(1-u)*.22,.52),i%3)
    else:
        # Iron chips follow a low falling arc and never rise across the torso.
        for i,(x,y,l,w,h,a) in enumerate([(-.10,-.10,.20,.11,.10,-.42),(-.17,-.04,.25,.12,.11,1.1),(.05,.04,.27,.11,.10,-.30),(.19,.12,.20,.08,.08,.42),(-.02,.18,.17,.10,.10,1.43),(.03,-.18,.15,.08,.10,-1.1),(.10,-.12,.17,.08,.09,.17)]):
            spread=t*.49
            u=np.array([math.cos(a+i*.45),math.sin(a+i*.45)])
            z=max(.01,(.19+.10*(i%3))*(1-t)+.55*t*(1-t)-.07*t)
            sd=1-.39*t
            yield (*mesh(x+u[0]*spread,y+u[1]*spread*.60,z,l*sd,w*sd,h*sd,a+t*.99,.65),i%3)

def ortho(p):
    x,y,z=p
    return (x+.24*y,.49*y-.80*z,.85*y+.50*z)
def render():
    from PIL import Image,ImageDraw
    light=np.array([-.38,-.54,.75]);light/=np.linalg.norm(light)
    for kind,size in [('entry',72),('death',68)]:
        strip=Image.new('RGBA',(8*size,size))
        for i in range(8):
            im=Image.new('RGBA',(size*3,size*3));d=ImageDraw.Draw(im);faces=[]
            t=i/7
            for vs,fs,mat in shapes(kind,i):
                for ids in fs:
                    tri=vs[list(ids)]
                    p=[ortho(q) for q in tri]
                    n=np.cross(tri[1]-tri[0],tri[2]-tri[0]);n/=np.linalg.norm(n)
                    if np.dot(n,[0,.85,.50])<-.02:continue
                    lam=max(0.,np.dot(light,n));highlight=lam**9
                    rgb=tuple(round(min(.90,c*(.66+.29*lam)+.26*highlight)*255) for c in PALS[kind][mat])
                    xy=[(3*(size*.5+x*size*.56),3*(size*.64+y*size*.56)) for x,y,_ in p]
                    alpha=round((238 if kind=='entry' else 227)*(1-t*t*.94))
                    faces.append((sum(z for _,_,z in p)/len(p),xy,(*rgb,alpha)))
            for _,xy,c in sorted(faces,key=lambda r:r[0]):d.polygon(xy,fill=c)
            strip.paste(im.resize((size,size),Image.Resampling.LANCZOS),(size*i,0))
        strip.save(ROOT/(kind+'.webp'),quality=83,method=6)
def glb():
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    for ki,k in enumerate(KINDS):
        mats=[]
        for j,c in enumerate(PALS[k]):
            m=bpy.data.materials.new(k+str(j));m.diffuse_color=(*c,1);mats.append(m)
        for i,(vs,fs,ma) in enumerate(shapes(k,2)):
            m=bpy.data.meshes.new(k+str(i));m.from_pydata(vs.tolist(),[],fs);m.update()
            o=bpy.data.objects.new(m.name,m);bpy.context.collection.objects.link(o);m.materials.append(mats[ma]);o.location.x=ki*2.5
    bpy.ops.export_scene.gltf(filepath=str(ROOT/'m1-entry-fall.glb'),export_format='GLB')
if __name__=='__main__':
    glb() if '--glb' in sys.argv else render()
