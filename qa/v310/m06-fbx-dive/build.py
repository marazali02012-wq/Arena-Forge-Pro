"""Glub's real flight and thrust curves animate the original copper diver art."""
from PIL import Image
import numpy as np,base64,re,io,json,gzip,sys
from pathlib import Path
here=Path(__file__).parent
s=Path(sys.argv[1]).read_text()
site=re.search(r'"afn_bulut_dalgici/attack":"data:image/webp;base64,([^"]+)',s)
original=Image.open(io.BytesIO(base64.b64decode(site[1]))).convert('RGBA')
assert original.size==(1024,512)
d=json.loads(gzip.decompress((here/'glub-samples.json.gz').read_bytes()))
A={k:v['p'] for k,v in d['actions'].items()}
yy,xx=np.mgrid[:256,:256].astype(float)
S=136;COL=8
def smooth(v):v=np.clip(v,0,1);return v*v*(3-2*v)
def coord(a,n,k,b=None):
 n=np.clip(n,1,len(A[a]));i=int(n)-1;j=min(i+1,len(A[a])-1)
 def at(h):
  p=np.array(A[a][h][k]);return p-A[a][h][b] if b else p
 return (1-n%1)*at(i)+(n%1)*at(j)
def delta(a,f,k,b=None):return coord(a,f,k,b)-coord(a,1,k,b)
def warp(img,theta,thrust,finx,finy,tuck,air):
 aa=np.asarray(img,dtype=float);aa[:,:,:3]*=aa[:,:,3:4]/255
 # Shape follows source hull pitch above boot soles; lower legs and game root remain planted in grounded states.
 hull=smooth((199-yy)/77)*smooth((xx-53)/32)*smooth((230-xx)/24)
 if air:hull=smooth((201-yy)/60)*smooth((xx-59)/32)*smooth((232-xx)/27)
 w=theta*hull
 dx=thrust*hull-(yy-125)*w
 dy=(xx-140)*w
 # Tail/fin root stays attached near the copper seam, rear flipper tip follows Wing4.
 fin=smooth((xx-163)/38)*smooth((159-yy)/44)*smooth((yy-70)/31)*smooth((236-xx)/15)
 dx+=fin*finx;dy+=fin*finy
 if air:
  k=smooth((yy-149)/29)*smooth((205-yy)/20)*smooth((xx-78)/35)*smooth((203-xx)/34)
  dx+=k*tuck*.26;dy-=k*tuck
 x=np.clip(xx-dx,0,254.999999);y=np.clip(yy-dy,0,254.999999)
 i=x.astype(int);j=y.astype(int);u=(x-i)[...,None];v=(y-j)[...,None]
 b=(aa[j,i]*(1-u)+aa[j,i+1]*u)*(1-v)+(aa[j+1,i]*(1-u)+aa[j+1,i+1]*u)*v
 b[:,:,:3]=b[:,:,:3]*255/np.maximum(.001,b[:,:,3:4])
 return Image.fromarray(np.uint8(np.clip(np.round(b),0,255))).resize((S,S),Image.Resampling.LANCZOS)
out=Image.new('RGBA',(S*8,S*6)); rows=[]
for idx in range(48):
 special=idx>=24;j=idx%24
 if special:
  # Choose bubble-free parts of the original drawing: new aerial pose does not fire a fake projectile.
  stock=([0,0,1,1,2,2,2,2]+[2]*10+[2,2,6,6,7,7])[j]
  a='Fast_Flying';f=np.interp(j,[0,6,7,13,16,17,20,23],[1,4,5,12,21,24,25,26])
  w=delta(a,f,'Wing4.L_end','Wing1.L')
  h=delta(a,f,'Torso','Root')
  as_air=6<=j<=16
  # Bank/tuck in response to measured fin stroke. Actual lift, landing and translation stay the game's.
  airWeight=float(smooth((j-5)/4)*smooth((17-j)/4)) if as_air else 0
  pitch=np.clip(.17*w[2]+.42*h[1],-.32,.23)*airWeight
  dx=np.clip(h[1]*36-5*w[0],-10,10)
  finx=np.clip(w[0]*30,-14,14)*airWeight;finy=np.clip(-w[2]*20,-25,30)*airWeight
  tuck=max(0,min(18,-w[2]*11))*airWeight
 else:
  stock=[0,0,0,1,1,1,2,2,2,3,3,3,4,4,4,5,5,5,6,6,6,7,7,7][j]
  a='Headbutt';f=np.interp(j,[0,7,8,9,13,18,22,23],[1,5,7,9,13,17,18,1])
  v=coord(a,f,'Head_end','Neck');z=coord(a,1,'Head_end','Neck')
  h=delta(a,f,'Torso','Root');w=delta(a,f,'Wing4.L_end','Wing1.L')
  pitch=np.clip((np.arctan2(v[2],-v[1])-np.arctan2(z[2],-z[1]))*.55,-.30,.23)
  dx=np.clip(h[1]*45,-14,8)
  finx=np.clip(w[0]*7,-7,7);finy=np.clip(-w[2]*4,-5,6);tuck=0;as_air=False
 x,y=stock%4*256,stock//4*256
 tile=warp(original.crop((x,y,x+256,y+256)),pitch,dx,finx,finy,tuck,as_air)
 assert tile.getbbox() and tile.getbbox()[1]>5
 out.paste(tile,(idx%8*S,idx//8*S))
 rows.append(dict(cell=idx,clip=a,sourceFrame=round(float(f),3),originalCell=stock,pitch=round(float(pitch),5),finXY=[round(float(finx),3),round(float(finy),3)],tuck=round(float(tuck),3)))
out.save(here/'cloud-fbx.webp',quality=88,method=6)
(here/'cells.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
