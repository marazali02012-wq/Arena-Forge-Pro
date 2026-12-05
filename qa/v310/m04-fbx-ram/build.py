"""Warp existing 2D ram cells, preserving their art; bone-space input from Bull.fbx."""
import base64, gzip, io, json, re, sys
from pathlib import Path
import numpy as np
from PIL import Image
here=Path(__file__).parent
s=Path(sys.argv[1]).read_text()
src=re.search(r'"afn_sicrayan_kocbasi/attack":"data:image/webp;base64,([^"]+)',s)
stock=Image.open(io.BytesIO(base64.b64decode(src[1]))).convert('RGBA')
d=json.loads(gzip.decompress((here/'bull-samples.json.gz').read_bytes()))
A={k.split('|')[-1]:v['keyframes'] for k,v in d['actions'].items()}
def diff(a,k,b): return np.array(a[k])-np.array(a[b])
def point(action,f,k,b):
 f=max(1,min(len(A[action]),f));i=int(f)-1;j=min(i+1,len(A[action])-1)
 return (1-f%1)*diff(A[action][i],k,b)+(f%1)*diff(A[action][j],k,b)
def smooth(g): return np.clip(g,0,1)**2*(3-2*np.clip(g,0,1))
yy,xx=np.mgrid[:80,:80].astype(float)
def sample(im,x,y):
 x=np.clip(x,0,78.9999);y=np.clip(y,0,78.9999)
 i=x.astype(int);j=y.astype(int)
 u=(x-i)[...,None];v=(y-j)[...,None]
 return (im[j,i]*(1-u)+im[j,i+1]*u)*(1-v)+(im[j+1,i]*(1-u)+im[j+1,i+1]*u)*v
out=Image.new('RGBA',(640,480))
rows=[]
for i in range(48):
 special=i>=24;j=i%24
 if not special:
  base=[0,0,0,1,1,1,2,2,2,3,3,4,4,4,5,5,5,6,6,6,7,7,7,7][j]
  # Index 9 is the first confirmed ordinary contact: source f19.
  f=np.interp(j,[0,8,9,14,23],[1,15,19,24,32]);act='Attack_Headbutt'
  ref=1; k=1
 else:
  base=[0,0,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,6,6,7,7][j]
  # 0–5 wind, 6–17 flight, 18–23 already landed. Fly via game trajectory.
  f=np.interp(j,[0,5,6,10,13,17,18,21,23],[1,6,7,15,22,29,33,43,53]);act='Jump_toIdle'
  ref=53;k=.84
 H=point(act,f,'Head','Body')-point(act,ref,'Head','Body')
 F=point(act,f,'FrontLowerLeg.L_end','Body')-point(act,ref,'FrontLowerLeg.L_end','Body')
 look=point(act,f,'Head_end','Head'); rest=point(act,ref,'Head_end','Head')
 ang=np.arctan2(-look[2],look[1])-np.arctan2(-rest[2],rest[1]);ang=(ang+np.pi)%(2*np.pi)-np.pi
 # 80px original sprite faces left; head region blended to fixed torso.
 # Root and rear hooves stay where original frames draw them.
 hdx=np.clip(H[1]*3.0,-4,3)*k; hdy=np.clip(-H[2]*2.65,-3.4,5.1)*k
 head=smooth((46-xx)/25)*smooth((57-yy)/19)
 a=np.clip(ang*.17,-.16,.16)*head
 strength=1.0 if special else .9
 dx=strength*(head*hdx-(yy-37)*a); dy=strength*(head*hdy+(xx-25)*a)
 if special and 6<=j<=17:
  # Lift/tuck feet inside the silhouette during flight only.
  env=smooth((j-5)/3)*smooth((18-j)/3)
  foot=smooth((42-xx)/19)*smooth((yy-46)/16)
  dx+=float(np.clip(F[1]*2.6,-4.2,4.2))*foot*env
  dy+=float(np.clip(-F[2]*4.0,-5,2))*foot*env
 edge=smooth((xx-1)/8)*smooth((78-xx)/8)
 dx*=edge;dy*=edge
 x=base%4*80;y=base//4*80
 rgba=np.asarray(stock.crop((x,y,x+80,y+80)),dtype=float)
 rgba[:,:,:3]*=rgba[:,:,3:4]/255
 v=sample(rgba,xx-dx,yy-dy);v[:,:,:3]=v[:,:,:3]*255/np.maximum(v[:,:,3:4],.001)
 dest=Image.fromarray(np.uint8(np.clip(np.round(v),0,255)))
 assert dest.getbbox() and 1<=dest.getbbox()[0] and dest.getbbox()[2]<=79, (i,dest.getbbox())
 out.paste(dest,(i%8*80,i//8*80))
 rows.append(dict(cell=i,stock=base,clip=act,frame=round(float(f),3),head=[round(float(x),3) for x in [hdx,hdy,ang]],hoof=[round(float(x),3) for x in F]))
out.save(here/'ram-fbx.webp',lossless=True,method=6)
(here/'cells.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
