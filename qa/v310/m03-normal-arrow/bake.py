"""Original ash-wood arrow with subdued olive feathers, baked from beveled 3D."""
from pathlib import Path
import math,numpy as np,sys
D=Path(__file__).resolve().parent
P=[(.81,.60,.37),(.88,.91,.85),(.62,.72,.38),(.77,.68,.47)]
def geo(p,q,rr,mat):
 p,q=np.array(p),np.array(q);v=(q-p)/np.linalg.norm(q-p)
 s=np.cross(v,[0,0,1.]);s/=np.linalg.norm(s);h=np.cross(v,s);verts=[]
 for n,r in enumerate(rr):
  c=p+(q-p)*n/(len(rr)-1)
  verts.extend(c+r*(s*math.cos(j*math.tau/6)+h*.76*math.sin(j*math.tau/6)) for j in range(6))
 n=len(verts);faces=[tuple(range(5,-1,-1)),tuple(range(n-6,n))]
 for i in range(0,n-6,6):faces.extend((i+j,i+(j+1)%6,i+(j+1)%6+6,i+j+6) for j in range(6))
 return np.array(verts),faces,mat
def scene():
 yield geo([-1.49,0,0],[.02,0,0],[.045,.057],0)
 yield geo([-.17,0,0],[.32,0,0],[.035,.132,.003],1)
 for i in range(3):
  a=i*math.tau/3
  yield geo([-1.02,.04*math.sin(a),.04*math.cos(a)],[-1.52,.13*math.sin(a),.13*math.cos(a)],[.010,.056,.009],2)
 yield geo([-1.28,0,0],[-1.1,0,0],[.044,.047],3)
def bake():
 from PIL import Image,ImageDraw,ImageFilter
 S=4;w,h=110,36;im=Image.new('RGBA',(w*S,h*S));dr=ImageDraw.Draw(im)
 dr.line((26*S,18*S,97*S,18*S),fill=(245,178,97,149),width=5*S)
 im=im.filter(ImageFilter.GaussianBlur(1.75*S));dr=ImageDraw.Draw(im)
 L=np.array([-.6,-.5,.7]);L/=np.linalg.norm(L)
 faces=[]
 for verts,fs,k in scene():
  for ids in fs:
   v=verts[list(ids)];n=np.cross(v[1]-v[0],v[2]-v[0]);n/=np.linalg.norm(n)
   if n[2]<-.07:continue
   t=max(0,np.dot(L,n));c=tuple(round(255*min(.98,c*(.72+.33*t)+.31*t**5)) for c in P[k])
   xy=[(S*(w*.763+x*50),S*(h*.5+(y-.10*z)*57)) for x,y,z in v]
   faces.append((v[:,2].mean(),xy,(*c,248)))
 for _,xy,c in sorted(faces,key=lambda x:x[0]):dr.polygon(xy,fill=c)
 im.resize((w,h),Image.Resampling.LANCZOS).save(D/'ash-arrow.webp',quality=90,method=6)
def glb():
 import bpy
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 a=[]
 for i,c in enumerate(P):
  m=bpy.data.materials.new('Arrow detail '+str(i));m.diffuse_color=(*c,1);a.append(m)
 for i,(v,f,k) in enumerate(scene()):
  m=bpy.data.meshes.new('detail '+str(i));m.from_pydata(v.tolist(),[],f);m.update();m.materials.append(a[k]);bpy.context.collection.objects.link(bpy.data.objects.new(m.name,m))
 bpy.ops.export_scene.gltf(filepath=str(D/'ash-arrow.glb'),export_format='GLB')
if __name__=='__main__':glb() if '--glb' in sys.argv else bake()
