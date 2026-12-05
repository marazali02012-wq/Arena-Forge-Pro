"""Original 3D obsidian/glass splinters, projected and lit for the 2D battle renderer."""
import math,json,struct
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
P=Path(__file__).parent
W,H,N,S=72,56,8,4
CAM=np.array([0.,-.57,.82]);LIGHT=np.array([-.21,-.45,.865])
def mesh(i):
 t=i/7
 out=[]
 for j,(x,y,z,dx,dy,dz,l,b,h,angle) in enumerate([
   (-.08,0,0,.66,-.02,.12,1.55,.165,.145,.27),
   (.23,.05,.14,.48,.37,.38,.75,.105,.105,.92),
   (.12,-.12,-.10,.28,-.28,-.23,.7,.075,.078,-.48),
   (.49,.17,.08,.70,.19,.22,.32,.073,.08,.55),
   (.17,.07,-.11,.51,-.01,-.31,.35,.059,.065,-.63)]):
  c=np.array([x+t*dx,y+t*dy,z+t*dz-.06*t*t])
  q=c+np.array([math.cos(angle),.18*j/4,math.sin(angle)])*l*(.66+.45*math.sin(math.pi*(t+.21))) * .56
  a=c-(q-c)*.63
  if i>=3:a+=(q-a)*.42*t
  s=.82+.30*math.sin(t*math.pi)
  v=np.array([a,c+[0,-b*s,0],c+[0,0,h*s],c+[0,b*s,0],c+[0,0,-h*s],q])
  shades=[(210,192,255),(106,88,185),(80,68,145),(160,130,234)]
  for k,col in enumerate(shades):
   m=1+k;n=1+(k+1)%4
   for u in ([0,m,n],[5,n,m]):
    out.append((v[u],col))
 return out
def render():
 strip=Image.new('RGBA',(W*N,H))
 for i in range(N):
  frame=Image.new('RGBA',(W*S,H*S)); d=ImageDraw.Draw(frame)
  alpha=[147,252,247,227,186,128,68,20][i]
  def pt(v):
   x,y,z=v
   return ((W*.44+x*21.5)*S,(H*.51-(y*.82+z*.57)*23)*S)
  for v,col in sorted(mesh(i),key=lambda q:q[0].mean(0)@CAM):
   n=np.cross(v[1]-v[0],v[2]-v[0]);n/=np.linalg.norm(n)
   if n@CAM<=0:continue
   m=.68+.63*max(0,n@LIGHT)
   d.polygon([pt(p) for p in v],fill=tuple(min(255,round(c*m))for c in col)+(alpha,))
  strip.paste(frame.resize((W,H),Image.Resampling.LANCZOS),(i*W,0))
 strip.save(P/'needle.webp',lossless=True,method=6)
def glb():
 p=[];cs=[];ns=[]
 for v,col in mesh(2):
  n=np.cross(v[1]-v[0],v[2]-v[0]);n/=np.linalg.norm(n)
  for x,y,z in v:
   p.append((x,z,-y));ns.append((n[0],n[2],-n[1]))
   cs.append([round(((q/255+.055)/1.055)**2.4*255)for q in col]+[255])
 p=np.array(p,'<f4');n=np.array(ns,'<f4');c=np.array(cs,'u1')
 b=p.tobytes()+n.tobytes()+c.tobytes()
 j={'asset':{'version':'2.0','generator':'Arena Forge / needle.py'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0}],
    'meshes':[{'primitives':[{'attributes':{'POSITION':0,'NORMAL':1,'COLOR_0':2},'material':0}]}],
    'materials':[{'name':'Faceted amethyst obsidian','pbrMetallicRoughness':{'metallicFactor':.25,'roughnessFactor':.48}}],
    'buffers':[{'byteLength':len(b)}],
    'bufferViews':[{'buffer':0,'byteOffset':o,'byteLength':k,'target':34962}for o,k in [(0,p.nbytes),(p.nbytes,n.nbytes),(p.nbytes+n.nbytes,c.nbytes)]],
    'accessors':[{'bufferView':0,'componentType':5126,'count':len(p),'type':'VEC3','min':p.min(0).tolist(),'max':p.max(0).tolist()},
    {'bufferView':1,'componentType':5126,'count':len(p),'type':'VEC3'},{'bufferView':2,'componentType':5121,'count':len(p),'type':'VEC4','normalized':True}]}
 a=json.dumps(j,separators=(',',':')).encode();a+=b' '*(-len(a)%4)
 (P/'needle.glb').write_bytes(struct.pack('<4sII',b'glTF',2,28+len(a)+len(b))+struct.pack('<I4s',len(a),b'JSON')+a+struct.pack('<I4s',len(b),b'BIN\0')+b)
if __name__=='__main__':render();glb()
