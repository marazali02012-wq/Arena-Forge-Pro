"""M09: sculpted basalt splinters and ember fragments, baked to the transparent mobile atlas."""
import math,struct,json
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
P=Path(__file__).parent
W,H,N,S=80,76,10,4
CAM=np.array([0.,-.62,.785]);LIGHT=np.array([-.26,-.44,.86])
ROCK=[(70,67,74),(111,95,97),(143,111,92),(192,133,76),(241,168,82)]
def chip(cx,cy,cz,a,b,h,rot,col,j):
 def p(x,y,z):
  return [cx+math.cos(rot)*x-math.sin(rot)*y,cy+math.sin(rot)*x+math.cos(rot)*y,cz+z]
 rim=[(-.85,-.64),(.40,-.88),(1.,-.34),(.85,.46),(.22,.90),(-.76,.66)]
 v=np.array([p(a*x,b*y,0)for x,y in rim]+[p(a*(x*.72+.20),b*(y*.62+.06),h*(.58+.31*math.sin(j+1.38*i)))for i,(x,y) in enumerate(rim)]+[p(.18*a,.05*b,h)])
 out=[]
 for i in range(6):
  k=(i+1)%6
  out.extend([(v[[i,k,k+6]],col[(i+j)%len(col)]),(v[[i,k+6,i+6]],col[(i+j+1)%len(col)]),(v[[i+6,k+6,12]],col[min(3,len(col)-1)])])
 for i in range(1,5):out.append((v[[0,i+1,i]],col[0]))
 return out
def stage(i):
 t=i/9; fly=math.sin(math.pi*min(1,t+.08));result=[]
 data=[
   (-.39,-.16,.34,.19,.16,-.33,-.52,-.17,.25),
   (.34,.13,.37,.18,.19,.45,.53,.14,.25),
   (-.16,.24,.24,.145,.15,.13,-.34,.28,.32),
   (.03,-.12,.185,.125,.14,-.47,.11,-.20,.39),
   (-.52,.10,.19,.095,.08,.60,-.46,.12,.45),
   (.49,-.27,.18,.10,.11,-.31,.41,-.14,.35),
 ]
 for j,(x,y,a,b,h,r,dx,dy,dz) in enumerate(data):
  result+=chip(x+t*dx,y+t*dy,-.02+fly*dz,a,b,h,r+t*(j-2)*.44,ROCK,j)
 for j,(x,y,dx,dy,dz) in enumerate([(-.24,0,-.67,.14,.86),(.16,.05,.49,.18,.81),(-.07,-.11,-.20,-.21,.95),(.37,.11,.51,-.29,.62),(-.30,.28,-.47,.18,.69),(.06,.14,.19,.19,.72)]):
  result+=chip(x+dx*t,y+dy*t,.06+fly*dz,.047+.02*(j%2),.048,.065+.073*(1-t),j*.71+t,
               [(150,71,37),(219,124,47),(255,172,62),(255,219,137)],j)
 return result
def bake():
 strip=Image.new('RGBA',(W*N,H))
 for i in range(N):
  frame=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(frame)
  alpha=(175,255,250,230,191,153,110,70,34,10)[i]
  def pt(v):
   x,y,z=v
   return ((W*.5+x*24)*S,(H*.73-(.785*y+.62*z)*27)*S)
  for v,col in sorted(stage(i),key=lambda q:q[0].mean(0)@CAM):
   n=np.cross(v[1]-v[0],v[2]-v[0]);n/=np.linalg.norm(n)
   if n@CAM<=0:continue
   m=.63+.72*max(0.,n@LIGHT)
   d.polygon([pt(p) for p in v],fill=tuple(min(255,round(c*m))for c in col)+(alpha,))
  strip.paste(frame.resize((W,H),Image.Resampling.LANCZOS),(i*W,0))
 strip.save(P/'forge.webp',lossless=True,method=6)
def glb():
 p=[];cs=[];ns=[]
 for v,col in stage(2):
  n=np.cross(v[1]-v[0],v[2]-v[0]);n/=np.linalg.norm(n)
  for x,y,z in v:
   p.append((x,z,-y));ns.append((n[0],n[2],-n[1]))
   cs.append([round(((q/255+.055)/1.055)**2.4*255)for q in col]+[255])
 p=np.array(p,'<f4');n=np.array(ns,'<f4');c=np.array(cs,'u1')
 b=p.tobytes()+n.tobytes()+c.tobytes()
 j={'asset':{'version':'2.0','generator':'Arena Forge / forge.py'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0}],
    'meshes':[{'primitives':[{'attributes':{'POSITION':0,'NORMAL':1,'COLOR_0':2},'material':0}]}],
    'materials':[{'name':'Basalt and forge embers','pbrMetallicRoughness':{'metallicFactor':.17,'roughnessFactor':.73}}],
    'buffers':[{'byteLength':len(b)}],
    'bufferViews':[{'buffer':0,'byteOffset':o,'byteLength':k,'target':34962}for o,k in [(0,p.nbytes),(p.nbytes,n.nbytes),(p.nbytes+n.nbytes,c.nbytes)]],
    'accessors':[{'bufferView':0,'componentType':5126,'count':len(p),'type':'VEC3','min':p.min(0).tolist(),'max':p.max(0).tolist()},
    {'bufferView':1,'componentType':5126,'count':len(p),'type':'VEC3'},{'bufferView':2,'componentType':5121,'count':len(p),'type':'VEC4','normalized':True}]}
 a=json.dumps(j,separators=(',',':')).encode();a+=b' '*(-len(a)%4)
 (P/'forge.glb').write_bytes(struct.pack('<4sII',b'glTF',2,28+len(a)+len(b))+struct.pack('<I4s',len(a),b'JSON')+a+struct.pack('<I4s',len(b),b'BIN\0')+b)
if __name__=='__main__':bake();glb()
