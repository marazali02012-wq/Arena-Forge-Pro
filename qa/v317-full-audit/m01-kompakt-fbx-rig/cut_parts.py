import json,sys
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from PIL import Image
root=Path(sys.argv[1]); out=root/'parts';out.mkdir(exist_ok=True)
im=Image.open(root/'parts-source.png').convert('RGBA')
assert im.size==(1254,1254),im.size
grid=[['helmet','chest','pelvis','shoulder_R'],['upperArm_R','lowerArm_R','hand_R','neck'],['thigh_R','shin_R','foot_R','shoulder_L'],['sword','cape_side','cape_back','knee']]
for row,arr in enumerate(grid):
 for col,k in enumerate(arr):
  xl,xr=[0,317,624,963,1254][col:col+2]
  yt,yb=[0,326,625,925,1254][row:row+2]
  p=np.array(im.crop((xl,yt,xr,yb)))
  mask=p[:,:,3]>=145
  lab,num=ndi.label(mask);n=np.bincount(lab.ravel());n[0]=0;kmax=n.argmax()
  assert n[kmax]>1200,(k,n[kmax])
  maxpart=ndi.binary_dilation(lab==kmax,iterations=2)
  a=p[:,:,3];p[:,:,3]=np.where(maxpart&(a>=24),np.round((a.astype(float)/255)**1.42*255),0).astype(np.uint8)
  p[p[:,:,3]==0,:3]=0
  rgba=Image.fromarray(p)
  rgba=rgba.crop(rgba.getbbox());rgba.save(out/(k+'.png'),optimize=True)
for x in ('upperArm','lowerArm','hand','thigh','shin','foot'):
 img=Image.open(out/(x+'_R.png')).convert('RGBA')
 p=np.array(img);p[:,:,:3]=np.clip(p[:,:,:3]*.82,0,255).astype(np.uint8)
 Image.fromarray(p).save(out/(x+'_L.png'),optimize=True)
print({p.stem:Image.open(p).size for p in out.glob('*.png')})
