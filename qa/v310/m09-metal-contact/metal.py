"""Build a narrow, bevelled 3D hammer-contact fan; no floor ring or area indicator."""
import math,struct,json
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
P=Path(__file__).parent
W,H,N,S=74,60,8,4
CAM=np.array([0.,-.67,.742]); LIGHT=np.array([-.36,-.43,.827])
def stage(i):
 t=i/7
 result=[]
 def shard(a,q,b,h,shades):
  a,q=np.array(a),np.array(q); c=a+(q-a)*.42
  v=np.array([a,c+[0,-b,0],c+[0,0,h],c+[0,b,0],c+[0,0,-h],q])
  for k,col in enumerate(shades):
   m=1+k;n=1+(k+1)%4
   result.extend([(v[[0,m,n]],col),(v[[5,n,m]],col)])
 steel=[(222,229,241),(115,141,168),(62,89,115),(176,197,216)]
 copper=[(251,196,118),(164,112,65),(113,76,55),(221,170,111)]
 for j,(x,y,z,angle,ll,bb,hh) in enumerate([
  (-.32,-.01,.44,-.49,1.16,.135,.158),(-.15,.10,.40,-.82,.89,.110,.130),
  (.03,-.23,.36,-.21,.59,.092,.095),(.09,-.08,.48,.30,.61,.098,.088)
 ]):
  c=np.array([x+t*(.30+j*.05),y+t*(-.12+j*.11),z+t*.12])
  q=c+np.array([math.cos(angle),.15*j,math.sin(angle)])*ll*(.81+.26*math.sin(math.pi*t))
  a=c+(q-c)*((t*.68)**1.9)
  shard(a,q,bb*(1-.55*t),hh*(1-.55*t),steel if j!=3 else copper)
 for j in range(5):
  a=np.array([.12+.12*j+t*(.11+j*.07),(-1)**j*(.13+.30*t),.11+.148*j+(.04+.2*j/5)*t])
  shard(a,a+[.13+.01*j,.02,.05*(j%2*2-1)],.036,.043,copper)
 return result
def bake():
 strip=Image.new('RGBA',(W*N,H))
 for i in range(N):
  im=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(im)
  def pt(v):
   x,y,z=v
   return ((W*.44+x*24)*S,(H*.55-(.742*y+.67*z)*26)*S)
  for v,col in sorted(stage(i),key=lambda q:q[0].mean(0)@CAM):
   n=np.cross(v[1]-v[0],v[2]-v[0]);n/=np.linalg.norm(n)
   if n@CAM<=0:continue
   m=.64+.72*max(0.,n@LIGHT)
   d.polygon([pt(p) for p in v],fill=tuple(min(255,round(c*m))for c in col)+((156,255,248,208,146,95,46,12)[i],))
  strip.paste(im.resize((W,H),Image.Resampling.LANCZOS),(i*W,0))
 strip.save(P/'metal.webp',lossless=True,method=6)
def glb():
 p=[];cs=[];ns=[]
 for v,col in stage(2):
  n=np.cross(v[1]-v[0],v[2]-v[0]);n/=np.linalg.norm(n)
  for x,y,z in v:
   p.append((x,z,-y));ns.append((n[0],n[2],-n[1]))
   cs.append([round(((q/255+.055)/1.055)**2.4*255)for q in col]+[255])
 p=np.array(p,'<f4');n=np.array(ns,'<f4');c=np.array(cs,'u1')
 b=p.tobytes()+n.tobytes()+c.tobytes()
 j={'asset':{'version':'2.0','generator':'Arena Forge / metal.py'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0}],
    'meshes':[{'primitives':[{'attributes':{'POSITION':0,'NORMAL':1,'COLOR_0':2},'material':0}]}],
    'materials':[{'name':'Hammer impact steel and copper','pbrMetallicRoughness':{'metallicFactor':.17,'roughnessFactor':.73}}],
    'buffers':[{'byteLength':len(b)}],
    'bufferViews':[{'buffer':0,'byteOffset':o,'byteLength':k,'target':34962}for o,k in [(0,p.nbytes),(p.nbytes,n.nbytes),(p.nbytes+n.nbytes,c.nbytes)]],
    'accessors':[{'bufferView':0,'componentType':5126,'count':len(p),'type':'VEC3','min':p.min(0).tolist(),'max':p.max(0).tolist()},
    {'bufferView':1,'componentType':5126,'count':len(p),'type':'VEC3'},{'bufferView':2,'componentType':5121,'count':len(p),'type':'VEC4','normalized':True}]}
 a=json.dumps(j,separators=(',',':')).encode();a+=b' '*(-len(a)%4)
 (P/'metal.glb').write_bytes(struct.pack('<4sII',b'glTF',2,28+len(a)+len(b))+struct.pack('<I4s',len(a),b'JSON')+a+struct.pack('<I4s',len(b),b'BIN\0')+b)
if __name__=='__main__':bake();glb()
