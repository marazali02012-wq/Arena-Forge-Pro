"""Keep the original 2D mole. Apply sampled punch and underground-rise bone curves."""
from pathlib import Path
import json,re,base64,io,gzip,sys
from PIL import Image
import numpy as np
here=Path(__file__).parent
d=json.loads(gzip.decompress((here/'samples.json.gz').read_bytes()))
A={k:v['values'] for f in d.values() for k,v in f['actions'].items()}
r=Path(sys.argv[1]).read_text()
match=re.search(r'"afn_toprak_yarici/attack":"data:image/webp;base64,([^"]+)',r)
img=Image.open(io.BytesIO(base64.b64decode(match[1]))).convert('RGBA');assert img.size==(320,160)
S=80;yy,xx=np.mgrid[:S,:S].astype(float)
def sm(x):v=np.clip(x,0,1);return v*v*(3-2*v)
def pts(k,f,b,rel=None):
 a=A[k];f=np.clip(f,1,len(a));i=int(f)-1;j=min(i+1,len(a)-1)
 def q(n):
  p=np.array(a[n][b]);return p-np.array(a[n][rel]) if rel else p
 return (1-f%1)*q(i)+(f%1)*q(j)
def v(k,f,b,rel=None,ref=1):return pts(k,f,b,rel)-pts(k,ref,b,rel)
# Left-facing view, near and far claw anchors from the stock sprites.
PAWS=[[(43,39,49,52),(32,37,23,50)],[(49,32,43,42),(39,29,27,35)],
 [(49,33,42,42),(39,30,27,35)],[(39,39,22,44),(38,33,24,38)],
 [(37,39,20,43),(34,35,16,37)],[(34,39,18,44),(31,32,16,37)],
 [(47,39,48,51),(32,39,23,50)],[(43,39,48,52),(33,38,24,51)]]
def warp(im,anchors,k,f,ref,depth):
 rgba=np.asarray(im,dtype=float);rgba[:,:,:3]*=rgba[:,:,3:4]/255
 H=v(k,f,'head','hips',ref);C=v(k,f,'chest','hips',ref)
 profile=sm((58-yy)/23)*sm((xx-1)/10)*sm((78-xx)/10)
 dx=profile*np.clip((H[1]+C[1])*11,-6,6)
 dy=profile*np.clip(-(H[2]+C[2])*12,-5,6)
 weight=np.ones_like(xx);partx=np.zeros_like(xx);party=np.zeros_like(xx)
 for i,(a,b,c,t) in enumerate(anchors):
  limb='r' if i==0 else 'l'
  w='wrist.'+limb
  dv=v(k,f,w,'chest',ref)
  m=(xx-a)*(c-a)+(yy-b)*(t-b);l=(c-a)**2+(t-b)**2
  q=np.clip(m/l,0,1.55);dist=np.hypot(xx-a-q*(c-a),yy-b-q*(t-b))
  mask=sm((14-dist)/10)*sm((m/l-.09)/.7)*sm((60-yy)/10)*sm((xx-1)/8)*sm((79-xx)/8)
  partx+=mask*np.clip(dv[1]*12+dv[0]*(-5 if i==0 else 5),-8,8)
  party+=mask*np.clip(-dv[2]*19,-11,7)
  weight=np.maximum(weight,mask)
 dx+=partx/weight;dy+=party/weight
 x=np.clip(xx-dx,0,78.99999);y=np.clip(yy-dy-depth,0,78.99999)
 i=x.astype(int);j=y.astype(int);u=(x-i)[...,None];w=(y-j)[...,None]
 a=(rgba[j,i]*(1-u)+rgba[j,i+1]*u)*(1-w)+(rgba[j+1,i]*(1-u)+rgba[j+1,i+1]*u)*w
 # Vertical emergence is clipped at the original foot baseline, not an extra root motion.
 if depth>0:a*=np.clip(64-yy,0,1)[...,None]
 a[:,:,:3]=a[:,:,:3]*255/np.maximum(.001,a[:,:,3:4])
 return Image.fromarray(np.uint8(np.clip(np.round(a),0,255)))
out=Image.new('RGBA',(640,400));rows=[]
for i in range(40):
 depth=0
 if i<24:
  k='Melee_Unarmed_Attack_Punch_A';ref=1;j=i
  stock=[0,0,1,1,1,2,2,2,2,3,3,3,4,4,4,5,5,5,6,6,6,7,7,7][j]
  f=np.interp(j,[0,5,8,9,13,19,23],[1,9,13,16,22,28,36])
 elif i<30:
  k='Spawn_Ground';ref=39;j=i-24;stock=[0,0,1,1,2,2][j]
  f=np.interp(j,[0,5],[36,22])
 else:
  k='Skeletons_Spawn_Ground';ref=107;j=i-30;stock=[0,0,1,1,2,2,6,6,7,7][j]
  f=np.interp(j,[0,3,6,9],[57,73,89,107])
  depth=np.clip((pts(k,107,'hips')[2]-pts(k,f,'hips')[2])*21,0,12)
 x,y=stock%4*80,stock//4*80
 tile=warp(img.crop((x,y,x+80,y+80)),PAWS[stock],k,f,ref,depth)
 assert tile.getbbox() and tile.getbbox()[1]>1
 out.paste(tile,(i%8*80,i//8*80))
 rows.append({'cell':i,'original':stock,'clip':k,'source':round(float(f),3),'floor_offset':round(float(depth),3)})
out.save(here/'earth-fbx.webp',lossless=True,method=6)
(here/'cells.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
