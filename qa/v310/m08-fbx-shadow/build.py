"""Retarget sampled KayKit 3D joints to the original 2D assassin, not a replacement model."""
from pathlib import Path
import base64,gzip,io,json,re,sys,hashlib
import numpy as np
from PIL import Image
h=Path(__file__).parent
D=json.loads(gzip.decompress((h/'samples.json.gz').read_bytes()))
A=D['actions']
assert D['fps']==30 and D['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca'
s=Path(sys.argv[1]).read_text()
g=json.loads(re.search(r'window\.AFP118Golge=(\{[^\n]+?\});',s)[1])
im=Image.open(io.BytesIO(base64.b64decode(g['attack'].split(',')[1]))).convert('RGBA')
assert im.size==(512,256)
YY,XX=np.mgrid[:128,:128].astype(float)
def shape(n):q=np.clip(n,0,1);return q*q*(3-2*q)
def joint(clip,f,k,relative='chest'):
 a=A[clip];i=f-a['first'];lo=int(i);hi=min(lo+1,len(a['values'])-1)
 def p(j):
  v=a['values'][j]
  return np.array(v[k])-np.array(v[relative])
 return p(lo)*(1-i%1)+p(hi)*(i%1)
def delta(clip,f,k,rel='chest'):return joint(clip,f,k,rel)-joint(clip,1,k,rel)
# left-facing stock pixels. Shoulder + elbow + fist, then tip; wrist path from 3D y/z.
ANCHOR={0:(((53,48),(40,65),(30,79),(10,92)),((75,45),(86,62),(84,79),(58,96))),
 1:(((48,47),(39,63),(28,77),(9,91)),((76,40),(92,45),(105,56),(118,72))),
 6:(((53,47),(42,63),(31,79),(12,97)),((73,46),(87,65),(88,80),(75,98))),
 7:(((52,46),(48,64),(39,79),(24,92)),((74,44),(85,64),(86,79),(65,98)))}
def retarget(tile,stock,clip,f,special):
 c=delta(clip,f,'chest','hips');hd=delta(clip,f,'head','hips')
 torso=shape((97-YY)/44)*shape((XX-7)/12)*shape((122-XX)/14)
 dx=torso*np.clip((c[1]+hd[1])*13,-11,9)
 dy=torso*np.clip(-(c[2]+hd[2])*20,-10,10)
 fields=[];masks=[]
 for i,(root,elbow,wrist,tip) in enumerate(ANCHOR[stock]):
  # Normal leads with the forward dagger; special lifts the rear blade while the other guards.
  side=('l' if i==0 else 'r') if special else ('r' if i==0 else 'l')
  a=np.array(root);b=np.array(wrist);t=np.array(tip)
  v=t-a;q=((XX-a[0])*v[0]+(YY-a[1])*v[1])/sum(v*v)
  z=np.clip(q,0,1.08)
  dist=np.hypot(XX-a[0]-z*v[0],YY-a[1]-z*v[1])
  m=np.exp(-.5*(dist/15)**2)*shape((q-.02)/.88)*shape(np.minimum(XX,127-XX)/19)
  w=delta(clip,f,'handslot.'+side);e=delta(clip,f,'lowerarm.'+side)
  strength=1 if (special and i==1) or (not special and i==0) else .66
  sx=np.clip(w[1]*(35 if not special else (-21 if i else 25))+w[0]*8,-23,22)*strength
  sy=np.clip(-w[2]*(31 if special else 27),-20,13)*strength
  mix=shape((q-.29)/.54)
  ax=m*(mix*sx+(1-mix)*np.clip(e[1]*18,-13,13)*strength)
  ay=m*(mix*sy+(1-mix)*np.clip(-e[2]*22,-17,9)*strength)
  fields.append((ax,ay));masks.append(m)
 v=np.maximum(1,masks[0]+masks[1])
 # Avoid pinning the dagger itself to the foot plane; feet are outside the arm masks.
 dx+=(fields[0][0]+fields[1][0])/v;dy+=(fields[0][1]+fields[1][1])/v
 feet=shape((121-YY)/14);dx*=feet;dy*=feet
 # Enforce an invertible continuous 2D warp even at blade/leg and cloak boundaries.
 dy_y,dy_x=np.gradient(dy);dx_y,dx_x=np.gradient(dx)
 v=np.max(np.sqrt(dx_y**2+dx_x**2+dy_y**2+dy_x**2))
 gain=min(1,.76/max(.001,v));dx*=gain;dy*=gain
 def sample(v,x,y):
  i=np.floor(x).astype(int);j=np.floor(y).astype(int);u=x-i;t=y-j
  return (v[j,i]*(1-u)+v[j,i+1]*u)*(1-t)+(v[j+1,i]*(1-u)+v[j+1,i+1]*u)*t
 x=XX.copy();y=YY.copy()
 for _ in range(14):
  x,y=np.clip(XX-sample(dx,x.clip(0,126.9999),y.clip(0,126.9999)),0,126.9999),np.clip(YY-sample(dy,x.clip(0,126.9999),y.clip(0,126.9999)),0,126.9999)
 rgba=np.asarray(tile,dtype=float);rgba[:,:,:3]*=rgba[:,:,3:4]/255
 i=x.astype(int);j=y.astype(int);u=(x-i)[...,None];v=(y-j)[...,None]
 a=(rgba[j,i]*(1-u)+rgba[j,i+1]*u)*(1-v)+(rgba[j+1,i]*(1-u)+rgba[j+1,i+1]*u)*v
 a[:,:,:3]*=255/np.maximum(.001,a[:,:,3:4])
 return Image.fromarray(np.uint8(np.clip(np.round(a),0,255)))
cells=[];out=Image.new('RGBA',(1024,640))
for n in range(40):
 special=n>=20
 clip='Melee_1H_Attack_Jump_Chop' if special else 'Melee_1H_Attack_Stab'
 if n<20:
  f=np.interp(n,[0,4,7,8,11,15,19],[1,7,13,16,22,32,46]);stock=0 if n<8 else 6 if n<13 else 7
 else:
  z=n-20;f=np.interp(z,[0,4,7,10,11,14,19],[1,10,17,22,25,30,41])
  stock=1 if z<11 else 6 if z<15 else 7
 x,y=stock%4*128,stock//4*128
 tile=retarget(im.crop((x,y,x+128,y+128)),stock,clip,float(f),special)
 assert tile.getbbox() and tile.getbbox()[3]>=116
 out.paste(tile,(n%8*128,n//8*128))
 cells.append({'cell':n,'source':round(float(f),3),'clip':clip,'stock':stock,'alpha_bounds':tile.getbbox()})
out.save(h/'shadow-fbx.webp',quality=94,alpha_quality=100,method=6)
(h/'cells.json').write_text(json.dumps(cells,separators=(',',':'))+'\n')
