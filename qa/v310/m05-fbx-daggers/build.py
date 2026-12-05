"""Two KayKit dual-wield curves deform only the original 2D attack/skill sprites."""
import base64,gzip,io,json,re,sys
from pathlib import Path
import numpy as np
from PIL import Image
here=Path(__file__).parent
raw=Path(sys.argv[1]).read_text()
d=json.loads(gzip.decompress((here/'source-samples.json.gz').read_bytes()))
A={k.rsplit('_',1)[-1]:v['values'] for k,v in d['actions'].items()}
S=144;COL=8
yy,xx=np.mgrid[:256,:256].astype(float)
def smooth(g):return np.clip(g,0,1)**2*(3-2*np.clip(g,0,1))
def at(seq,j,k):
 j=max(1,min(len(seq),j));a=int(j)-1;b=min(a+1,len(seq)-1)
 def v(i):return np.array(seq[i][k])-seq[i]['chest']
 return (1-j%1)*v(a)+(j%1)*v(b)
def ang(v):return np.arctan2(-v[2],-v[1])
# Visible wrist placements and corresponding shoulder anchors in the existing stock cells.
P=[
 ((112,94,70,146),(149,94,188,136)),((120,109,67,149),(160,103,196,150)),
 ((111,79,62,92),(157,97,206,145)),((156,90,223,84),(136,108,160,125)),
 ((155,88,219,100),(122,111,128,145)),((151,91,220,99),(135,103,100,142)),
 ((117,106,77,144),(153,106,195,133)),((112,96,72,146),(155,96,192,138))
]
def warp(im,pose,seq,f,accent,scale):
 base=np.asarray(im,dtype=float)
 base[:,:,:3]*=base[:,:,3:4]/255
 H=(at(seq,f,'head')-at(seq,f,'hips'))-(at(seq,1,'head')-at(seq,1,'hips'))
 chest=(at(seq,f,'chest')-at(seq,f,'hips'))-(at(seq,1,'chest')-at(seq,1,'hips'))
 weight=np.zeros_like(xx);DX=np.zeros_like(xx);DY=np.zeros_like(xx)
 for i,(sx,sy,wx,wy) in enumerate(pose):
  b='r' if i==0 else 'l';w='wrist.'+b;slot='handslot.'+b
  a0=at(seq,1,w);a=at(seq,f,w);q=at(seq,f,slot)-a;q0=at(seq,1,slot)-a0
  angle=(ang(q)-ang(q0)+np.pi)%(np.pi*2)-np.pi
  dx=np.clip((-(a[1]-a0[1])+(.38 if i==1 else -.31)*(a[0]-a0[0]))*39,-22,22)*scale
  dy=np.clip(-(a[2]-a0[2])*58,-31,10)*scale
  vx,vy=wx-sx,wy-sy;l2=max(vx*vx+vy*vy,1)
  t=((xx-sx)*vx+(yy-sy)*vy)/l2
  ortho=np.hypot(xx-sx-np.clip(t,0,1.56)*vx,yy-sy-np.clip(t,0,1.56)*vy)
  mask=smooth((37-ortho)/29)*smooth((t-.05)/.83)*smooth((176-yy)/28)
  mask*=smooth((xx-2)/14)*smooth((254-xx)/19)
  # Blend arm control toward shoulder, preserving helmet/legs, with local grip angle.
  a=np.clip(angle*.09,-.14,.14)*scale
  DX+=mask*(dx-a*(yy-wy));DY+=mask*(dy+a*(xx-wx))
  weight+=mask
  accent.append([round(float(dx),3),round(float(dy),3),round(float(a),4)])
 # Keep shoulders/gloves attached in any overlapping hand region.
 DX/=np.maximum(1,weight);DY/=np.maximum(1,weight)
 # Shoulder and torso follow source chest pitch, not engine position.
 head=smooth((125-yy)/72);body=smooth((175-yy)/112)
 body*=smooth((xx-2)/19)*smooth((254-xx)/25)
 h=head*H[1]+(1-head)*chest[1]
 v=head*H[2]+(1-head)*chest[2]
 DX+=body*np.clip(-h*(47 if scale>1 else 27),-15,22)
 DY+=body*np.clip(-v*(46 if scale>1 else 34),-7,11)
 x=np.clip(xx-DX,0,254.999999);y=np.clip(yy-DY,0,254.999999)
 i=x.astype(int);j=y.astype(int);u=(x-i)[...,None];v=(y-j)[...,None]
 b=(base[j,i]*(1-u)+base[j,i+1]*u)*(1-v)+(base[j+1,i]*(1-u)+base[j+1,i+1]*u)*v
 b[:,:,:3]=b[:,:,:3]*255/np.maximum(.0001,b[:,:,3:4])
 return Image.fromarray(np.uint8(np.clip(np.round(b),0,255))).resize((S,S),Image.Resampling.LANCZOS)
rows=[];out=Image.new('RGBA',(COL*S,6*S))
for special in (False,True):
 tag='skill' if special else 'attack'
 src=re.search(r'"afn_alize_bicakli/'+tag+r'":"data:image/webp;base64,([^"]+)',raw)
 im=Image.open(io.BytesIO(base64.b64decode(src[1]))).convert('RGBA')
 assert im.size==(1024,512)
 action='Slice' if special else 'Stab';seq=A[action]
 stocks=[0,0,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,6,6,7,7] if special else [0,0,0,1,1,1,2,2,2,3,3,3,4,4,4,5,5,5,6,6,6,7,7,7]
 for j,idx in enumerate(stocks):
  if special:
   # Wind 0–7, cast 8–15, real behind-target impact 16, rec 16–23.
   f=np.interp(j,[0,7,8,13,15,16,20,23],[1,12,13,19,21,25,30,36])
  else:
   # Real normal first contact starts at cell 9.
   f=np.interp(j,[0,5,8,9,13,19,23],[1,7,12,19,25,38,49])
  x,y=idx%4*256,idx//4*256
  k=j+24*special;offset=[]
  w=warp(im.crop((x,y,x+256,y+256)),P[idx],seq,f,offset,1.2 if special else 1.0)
  out.paste(w,(k%COL*S,k//COL*S))
  rows.append({'cell':k,'stock':idx,'clip':action,'frame':float(round(f,4)),'wristDelta':offset})
out.save(here/'alize-fbx.webp',quality=87,method=6,exact=False)
(here/'cells.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
