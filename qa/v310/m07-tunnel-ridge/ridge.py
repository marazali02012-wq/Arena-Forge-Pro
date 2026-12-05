"""Original 3D faceted ground displacement; rasterize the same meshes for mobile Canvas."""
from pathlib import Path
import math, json, struct
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
W,H,F,S=96,54,8,3
out=Path(__file__).resolve().parent
# X is travel direction. Camera points down from -Y; light is above-left.
light=np.array([-.53,-.59,.86]); light/=np.linalg.norm(light)
camera=np.array([0,-.85,.53])
def rock(x,y,z,rx,ry,rz,seed,color):
 rng=np.random.default_rng(seed)
 n=6
 angles=(np.arange(n)+rng.uniform(-.17,.17,n))*math.tau/n
 radial=rng.uniform(.78,1.14,n)
 rings=[]
 for scale,h in [(0.9,0),(1,.29),(.69,.89)]:
  rings.extend([(x+rx*(math.cos(a)*r*scale+.18*h),y+ry*math.sin(a)*r*scale,z+rz*h*rng.uniform(.77,1.17)) for a,r in zip(angles,radial)])
 q=np.array([(x+.18*rx,y-.15*ry,z+rz),*rings,(x,y,z)])
 tris=[]
 for i in range(n):
  j=(i+1)%n
  tris.extend([(len(q)-1,1+j,1+i),(1+i,1+j,1+n+j),(1+i,1+n+j,1+n+i),
   (1+n+i,1+n+j,1+2*n+j),(1+n+i,1+2*n+j,1+2*n+i),(0,1+2*n+i,1+2*n+j)])
 return [(q[list(t)],color,rng.uniform(.87,1.13)) for t in tris]
def scene(f):
 a=[]
 # Crests are low and point up only where the animated pressure wave reaches them.
 for j,(x,y,rx,ry,h,col) in enumerate([
  (-1.17,.04,.38,.29,.28,(126,89,56)),(-.70,-.28,.42,.26,.53,(161,116,73)),
  (-.41,.27,.53,.27,.59,(125,98,72)),(.04,-.14,.48,.32,.72,(163,122,78)),
  (.46,.19,.48,.28,.61,(148,111,76)),(.89,-.02,.37,.29,.45,(181,135,86)),
  ]):
  t=f/7
  phase=(j*.146+t*1.03)%1
  push=math.sin(math.pi*phase)**1.05
  env=min(1,.42+t*2.7,2.16-t*1.65)
  a.extend(rock(x,y,-.09,rx,ry,.09+h*(.28+.72*push)*env,800+j,col))
  if j in [1,3,5] and .19<phase<.81:
   for k in range(2):
    cy=y+(-1 if k==0 else 1)*(.38+.35*phase)
    a.extend(rock(x-.11+.16*k,cy,.08+.11*math.sin(math.pi*phase),.085-.016*k,.075,.075,911+j*5+k,(177,133,89)))
 return a
def make_atlas():
 strip=Image.new('RGBA',(W*F,H))
 for f in range(F):
  tris=scene(f)
  width,height=W*S,H*S
  def px(v):
   x,y,z=v
   return ((W*.56+x*22)*S,(H*.68-(y*.53+z*.85)*24)*S)
  frame=Image.new('RGBA',(width,height))
  shadow=Image.new('RGBA',(width,height))
  draw=ImageDraw.Draw(shadow)
  for x,y,rx,ry in [(-.77,-.04,16,4.1),(-.05,.02,22,6),(.67,.07,15,4.8)]:
   p,q=px((x,y,0))
   draw.ellipse((p-rx*S,q-ry*S,p+rx*S,q+ry*S),fill=(42,25,19,120))
  frame.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(1.7*S)))
  draw=ImageDraw.Draw(frame)
  for v,c,var in sorted(tris,key=lambda t:float(np.mean(t[0],axis=0)@camera)):
   n=np.cross(v[1]-v[0],v[2]-v[0]);norm=np.linalg.norm(n)
   if not norm:continue
   n/=norm
   if n@camera<=0:continue
   diffuse=max(0,float(n@light));mul=(.40+.80*diffuse)*var
   rgb=tuple(min(255,round(x*mul+(11 if k==0 else 4))) for k,x in enumerate(c))
   draw.polygon([px(vv) for vv in v],fill=(*rgb,255))
  strip.paste(frame.resize((W,H),Image.Resampling.LANCZOS),(W*f,0))
 strip.save(out/'ridge.webp',lossless=True,method=6)
def make_glb():
 xyz=[]; colors=[]
 for v,c,_ in scene(3):
  for x,y,z in v:
   xyz.append((x,z,-y))
   colors.append([round(((ch/255+.055)/1.055)**2.4*255) for ch in c]+[255])
 p=np.array(xyz,'<f4'); vc=np.array(colors,'u1').tobytes()
 binary=p.tobytes()+vc
 j={'asset':{'version':'2.0','generator':'Forge Arena - original ridge.py'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0}],
 'meshes':[{'primitives':[{'attributes':{'POSITION':0,'COLOR_0':1},'material':0}]}],
 'materials':[{'name':'Warm shale and dust','pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':.93}}],
 'buffers':[{'byteLength':len(binary)}],
 'bufferViews':[{'buffer':0,'byteLength':p.nbytes,'byteOffset':0,'target':34962},{'buffer':0,'byteLength':len(vc),'byteOffset':p.nbytes,'target':34962}],
 'accessors':[{'bufferView':0,'componentType':5126,'count':len(p),'type':'VEC3','min':p.min(0).tolist(),'max':p.max(0).tolist()},
 {'bufferView':1,'componentType':5121,'normalized':True,'count':len(p),'type':'VEC4'}]}
 table=json.dumps(j,separators=(',',':')).encode(); table+=b' '*(-len(table)%4); binary+=b'\0'*(-len(binary)%4)
 (out/'ridge.glb').write_bytes(struct.pack('<4sII',b'glTF',2,28+len(table)+len(binary))+struct.pack('<I4s',len(table),b'JSON')+table+struct.pack('<I4s',len(binary),b'BIN\0')+binary)
 print('GLB triangles',len(p)//3)
if __name__=='__main__':make_atlas();make_glb()
