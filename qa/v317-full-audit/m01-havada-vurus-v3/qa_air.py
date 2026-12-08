import json,math,sys
from pathlib import Path
import numpy as np
from PIL import Image
D=Path(sys.argv[1]).resolve()
def load(p,check=False):
 s=p.read_text().split("if len(sys.argv)>2 and sys.argv[2]=='frames':")[0]
 if check:
  s=s.replace(" return canvas.convert('RGB'),r",""" from scipy import ndimage as ndi
 lab,n=ndi.label(np.array(layer)[:,:,3]>100)
 sizes=np.bincount(lab.ravel())[1:]; r['visible_islands']=sorted([int(x) for x in sizes if x>16],reverse=True)
 return canvas.convert('RGB'),r""")
 ns={};exec(compile(s,str(p),'exec'),ns);return ns
old=load(D/'air/rig-v2.py');new=load(D/'air/rig.py',True)
for k in ['R','L']:
 im=new['I']['foot_'+k];assert im.width<old['I']['foot_'+k].width
for at in ('SWORD_1','SWORD_2'):
 pix=new['I']['sword'].getpixel(tuple(new[at].astype(int)))
 assert pix[3]>215 and pix[0]>pix[2] and pix[0]<160,(at,pix)
formats=[('idle',20,225,False,1),('walk',22,225,False,2),('walk',22,237,True,2),('attack',27,225,False,1),('defend',20,225,False,1),('hurt',15,225,False,1),('jump',10,225,False,1),('aerial',17,225,False,1),('land',14,225,False,1),('idle',14,225,False,1)]
max_old_error=0; old_angles=[];errs=[]
for f in np.linspace(0,1,27):
 _,_,_,_,_,_,_,arms,_,phi,_=old['position']('attack',float(f),225,{})
 for side,(sh,el,w,palm) in arms.items():
  ang=old['angle'](palm-w)-.25
  cfg='hand_'+side
  cuff=palm+old['R'](ang)@(old['point'](cfg,.17,.54)-old['point'](cfg,.5,.52))
  max_old_error=max(max_old_error,float(np.linalg.norm(cuff-w)))
  old_angles.append(ang-phi)
scene=[]
for mode,n,x,flip,c in formats:
 frames,rows=new['seq'](mode,n,x,flip,c)
 for i,z in enumerate(rows):
  if len(z['visible_islands'])>1:
   errs.append([mode,i,z['visible_islands']])
   frames[i].save(D/'air'/'render'/f'qa-{mode}-{i}.png')
 scene.append(rows)
first=[r for v in scene for r in v]
air=scene[7]
at=[(i,r['height']) for i,r in enumerate(air) if r['phi']>.25 and r['height']>31]
assert at and all(r['height']>0 for r in air)
assert all(r['gripError']==r['cuffError']==0 and r['gloveAngleRelative']==[.2,.36] for r in first)
assert scene[6][-1]['height']==air[0]['height'] and air[-1]['height']==scene[8][0]['height'] and scene[8][-1]['height']==0
gif=Image.open(D/'air'/'render'/'M01_savas.gif')
assert gif.n_frames==len(first)
for i in range(gif.n_frames):gif.seek(i);gif.load()
dig={'frames':gif.n_frames,'airborne_slash_frames':len(air),'impact_poses':at,'hilt_cuff_max_px':max(r['cuffError'] for r in first),'v2_cuff_max_px':round(max_old_error,3),'boots_px':{s:[old['I']['foot_'+s].size,new['I']['foot_'+s].size] for s in 'LR'},'visible_gaps':errs,'sources':{'strike':'Sword_Aerial_A','recovery':'Sword_Aerial_A_Rec'},'orientation_offset':[.2,.36]}
(D/'air'/'render'/'Ozet.json').write_text(json.dumps(dig,indent=2)+'\n')
print(json.dumps(dig))
assert not errs,errs
