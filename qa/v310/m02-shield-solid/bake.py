from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,math,sys
D=Path(__file__).resolve().parent
PALS=[(.42,.53,.61),(.64,.72,.73),(.77,.83,.80),(.41,.40,.35)]
W,H=112,44
def mesh(cx,cy,cz,length,width,h,angle,lean):
 q=np.array([[-.58,-.32],[-.36,-.6],[.55,-.36],[.71,.09],[.27,.49],[-.48,.37]])
 c,s=math.cos(angle),math.sin(angle);R=np.array([[c,-s,0],[s,c,0],[0,0,1]])
 a=np.array([[x*length,y*width,0] for x,y in q]+[(x*length*.73+lean,y*width*.67,h*(.65+.52*x)) for x,y in q])
 v=a@R.T+[cx,cy,cz];fs=[tuple(range(5,-1,-1)),tuple(range(6,12))]
 fs.extend((j,(j+1)%6,(j+1)%6+6,j+6) for j in range(6))
 return v,fs
SHAPES=[
 (-.36,-.09,.60,.22,.16,.22,.17,0),(-.03,.18,.66,.25,.13,-.20,.20,1),
 (.13,-.20,.53,.24,.19,.20,.17,0),(.39,.08,.53,.26,.19,-.17,.18,1),
 (.63,-.03,.40,.19,.14,-.19,.15,2),(.56,.18,.17,.12,.14,.41,.04,3),
 (.15,.37,.20,.15,.12,-.50,.03,3),(.47,-.34,.32,.14,.14,.43,.10,0),
 (.84,.17,.18,.10,.09,-.33,.03,2),(.12,-.42,.13,.12,.09,.50,.03,3),
 (.93,-.16,.11,.12,.11,.74,.02,1)]
def scene(frame):
 t=frame/7
 for i,(x,y,n,w,h,a,l,m) in enumerate(SHAPES):
  kick=max(0,min(1,t*1.95-i*.055))
  jitter=math.sin(kick*math.pi)*(0.10+0.08*(i%3)) if i>=5 else math.sin(kick*math.pi)*.045
  shrink=1-.46*t*t
  z=jitter if i>=5 else .014
  yield (*mesh(x+.38*kick*(.43+(i%5)*.12),y*(.75+kick*.45),z,n*shrink,w*shrink,h*(1.58-.62*t)*(.84+.28*kick),a+.13*kick*(1-i%2),l),m)
def view(x,y,z):
 return (W*.31+51*(x+.23*y),H*.75+51*(-.35*y-.82*z+.035*x),.75*y+.56*z)
def render():
 atlas=Image.new('RGBA',(4*W,2*H));S=3
 light=np.array([-.38,-.63,.72]);light/=np.linalg.norm(light)
 for i in range(8):
  t=i/7;shadow=Image.new('RGBA',(W*S,H*S));s=ImageDraw.Draw(shadow)
  s.ellipse((24*S,27*S,(85+min(i,4)*2)*S,36*S),fill=(27,27,26,math.ceil(102*(1-t)**1.4)))
  im=shadow.filter(ImageFilter.GaussianBlur(1.5*S));d=ImageDraw.Draw(im);faces=[]
  for v,fs,p in scene(i):
   for f in fs:
    shape=v[list(f)]
    n=np.cross(shape[1]-shape[0],shape[2]-shape[0]);n/=np.linalg.norm(n)
    if np.dot(n,[.03,.65,.75])<-.04:continue
    L=max(0.,np.dot(n,light));al=round(244*(1-.88*t*t))
    rgb=tuple(round(255*min(.96,c*(.58+.52*L)+.34*L**6)) for c in PALS[p])
    pr=[view(*p) for p in shape];faces.append((sum(p[2] for p in pr)/len(pr),[(x*S,y*S) for x,y,z in pr],(*rgb,al)))
  for _,a,c in sorted(faces,key=lambda o:o[0]):d.polygon(a,fill=c)
  im=im.resize((W,H),Image.Resampling.LANCZOS)
  atlas.paste(im,(i%4*W,i//4*H))
 atlas.save(D/'shield-ground.webp',quality=86,method=6)
def glb():
 import bpy
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 materials=[]
 for i,p in enumerate(PALS):
  m=bpy.data.materials.new('Armored impact '+str(i));m.diffuse_color=(*p,1);materials.append(m)
 for i,(v,fs,p) in enumerate(scene(2)):
  m=bpy.data.meshes.new('Plate '+str(i));m.from_pydata(v.tolist(),[],fs);m.materials.append(materials[p]);m.update()
  bpy.context.collection.objects.link(bpy.data.objects.new(m.name,m))
 bpy.ops.export_scene.gltf(filepath=str(D/'shield-ground.glb'),export_format='GLB')
if __name__=='__main__': glb() if '--glb' in sys.argv else render()
