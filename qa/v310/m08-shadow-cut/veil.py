"""Create original tapered 3D shadow folds; CPU raster with transparent background."""
from pathlib import Path
import json, math, struct
import numpy as np
from PIL import Image,ImageDraw
P=Path(__file__).resolve().parent
W,H,N,S=88,64,8,3
cam=np.array([0,-.72,.69]);light=np.array([-.28,-.46,.85])
profiles=[[(0,.07,.06),(.16,.17,.105),(.42,.21,.10),(.71,.13,.16),(1,.03,.07)],
          [(0,.06,.05),(.23,.13,.075),(.48,.14,.082),(.78,.07,.10),(1,.012,.06)],
          [(0,.04,.035),(.19,.09,.064),(.50,.065,.055),(.72,.035,.09),(1,.018,.06)]]
def build(frame):
 t=frame/7
 tri=[]
 for j,rows in enumerate(profiles):
  cx=[-1.54,-1.87,-1.20][j];cy=[-.06,.31,-.29][j];base=[.34,.21,.53][j]
  length=[3.15,2.62,2.90][j]*(.83+.17*math.sin(t*math.pi/2))
  colors=[(120,76,175),(135,84,192),(103,67,150),(72,44,115),(155,110,203)]
  rs=[]
  for i,(xp,bb,hh) in enumerate(rows):
   x=cx+xp*length+.31*t
   y=cy+.12*math.sin(xp*5+j*.75+t*2)
   h=base+.16*math.sin(xp*4+j*.85+t*3)-.1*t
   b=bb*(1+.30*t)
   rs.append(np.array([(x,y-b,h),(x,y-b*.31,h+hh),(x,y+b*.41,h+hh*.4),(x,y+b,h-.02),(x,y,h-hh*.48)]))
  for i in range(len(rs)-1):
   for k in range(5):
    a,b=rs[i],rs[i+1];n=(k+1)%5; color=colors[k]
    tri.extend([(np.array([a[k],b[n],b[k]]),color),(np.array([a[k],a[n],b[n]]),color)])
  for end,r in enumerate([rs[0],rs[-1]]):
   for k in range(1,4):
    tri.append((np.array([r[0],r[k] if end else r[k+1],r[k+1] if end else r[k]]),(102,65,151)))
 # Individual bent, small diamond fragments, not another X slash.
 for j in range(6):
  f=(j/6+.11*t)%1;x=-1.37+2.7*f;y=(-1 if j%2 else 1)*(.42+.14*t+.11*math.sin(j))
  z=.35+.29*math.sin(j*2.05)+.21*t
  v=np.array([(x-.09,y,z),(x,y-.049,z-.038),(x+.08,y,z+.047),(x,y+.037,z+.018),(x,y,z+.083)])
  for a,k,b in [(0,3,4),(3,2,4),(2,1,4),(1,0,4),(0,2,3),(0,1,2)]:
   tri.append((v[[a,k,b]],(170,131,231)))
 return tri
def atlas():
 strip=Image.new('RGBA',(W*N,H))
 def pt(v):
  x,y,z=v
  return ((W*.50+x*20.4)*S,(H*.64-(y*.69+z*.72)*34)*S)
 for f in range(N):
  frame=Image.new('RGBA',(W*S,H*S))
  d=ImageDraw.Draw(frame)
  for v,c in sorted(build(f),key=lambda t:float(t[0].mean(0)@cam)):
   n=np.cross(v[1]-v[0],v[2]-v[0]);k=np.linalg.norm(n)
   if not k:continue
   n/=k
   if n@cam<=0:continue
   m=.56+.71*max(0,n@light)
   color=tuple(min(255,round(m*x))for x in c)
   d.polygon([pt(e) for e in v],fill=(*color,235))
  strip.paste(frame.resize((W,H),Image.Resampling.LANCZOS),(f*W,0))
 strip.save(P/'veil.webp',lossless=True,method=6)
def glb():
 po=[];co=[]
 for v,c in build(3):
  for x,y,z in v:
   po.append((x,z,-y))
   co.append([round(((k/255+.055)/1.055)**2.4*255) for k in c]+[255])
 p=np.array(po,'<f4')
 v=np.array(co,'u1').tobytes();b=p.tobytes()+v
 j={'asset':{'version':'2.0','generator':'Arena Forge / shadow-fold veil.py'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0}],'meshes':[{'primitives':[{'attributes':{'POSITION':0,'COLOR_0':1},'material':0}]}],'materials':[{'name':'Violet ceramic folds','pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':.78}}],
 'buffers':[{'byteLength':len(b)}],'bufferViews':[{'buffer':0,'byteOffset':0,'byteLength':p.nbytes,'target':34962},{'buffer':0,'byteOffset':p.nbytes,'byteLength':len(v),'target':34962}],
 'accessors':[{'bufferView':0,'componentType':5126,'count':len(p),'type':'VEC3','min':p.min(0).tolist(),'max':p.max(0).tolist()},{'bufferView':1,'componentType':5121,'normalized':True,'count':len(p),'type':'VEC4'}]}
 a=json.dumps(j,separators=(',',':')).encode();a+=b' '*(-len(a)%4)
 (P/'veil.glb').write_bytes(struct.pack('<4sII',b'glTF',2,28+len(a)+len(b))+struct.pack('<I4s',len(a),b'JSON')+a+struct.pack('<I4s',len(b),b'BIN\0')+b)
 print('triangles',len(p)//3)
if __name__=='__main__':atlas();glb()
