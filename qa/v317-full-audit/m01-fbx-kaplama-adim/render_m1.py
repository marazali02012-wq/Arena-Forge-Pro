import json, math, sys, hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageChops,ImageFont,ImageEnhance
import numpy as np
base=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
I=Image.open(base/'reference.png').convert('RGBA')
P=json.loads((base/'poses.json').read_text()); clips=P['clips']
assert P['bones']==65 and min(len(q) for q in clips.values())>=35
def v(x,y):return np.array([x,y],float)
def mat(a):return np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
def ang(b):return math.atan2(b[1],b[0])
def clamp(x,l,h):return min(max(x,l),h)
spec={
'cape':[(28,254),(32,220),(48,207),(66,199),(83,178),(106,198),(89,225),(78,254),(67,265),(57,296),(46,295),(41,270),(48,251),(40,244),(29,258)],
'body':[(88,191),(105,172),(123,167),(151,170),(160,178),(158,208),(151,234),(160,249),(150,264),(126,270),(105,267),(96,254),(91,230),(83,213)],
'head':[(89,114),(92,102),(104,88),(119,86),(123,91),(115,102),(114,117),(124,121),(138,113),(140,107),(132,94),(137,95),(145,101),(155,115),(163,127),(164,148),(159,158),(166,168),(158,177),(149,179),(137,173),(125,166),(113,155),(104,149),(106,136),(99,126)],
'shoulder':[(94,149),(101,145),(115,151),(129,160),(136,174),(136,187),(129,202),(112,210),(95,207),(80,200),(76,184),(88,175),(97,169)],
'upper':[(112,191),(130,190),(141,198),(143,211),(139,225),(124,236),(112,231),(108,220),(106,207)],
'fore':[(125,209),(139,207),(153,211),(158,211),(160,218),(157,229),(153,237),(146,236),(132,241),(122,231)],
'back_thigh':[(98,241),(116,239),(131,253),(126,270),(118,284),(103,282),(101,269)],
'back_shin':[(104,270),(125,268),(124,278),(116,299),(102,301),(96,294),(103,282)],
'back_boot':[(99,290),(111,287),(118,293),(120,301),(133,307),(130,314),(93,313),(94,300)],
'near_thigh':[(121,242),(138,237),(149,242),(166,254),(162,268),(151,284),(135,283),(127,267)],
'near_shin':[(136,272),(155,273),(157,284),(151,295),(149,303),(135,303),(128,296),(135,287)],
'near_boot':[(129,294),(133,289),(143,286),(152,290),(154,298),(166,302),(169,309),(165,317),(128,317),(121,313),(120,305)],
'sword':[(163,255),(166,245),(177,232),(174,224),(181,214),(193,215),(200,222),(194,229),(211,244),(246,274),(256,283),(270,305),(247,299),(221,280),(184,252),(174,261)]
}
src=np.array(I)
backgrounds=np.array([[31,41,53],[51,64,76],[70,83,96],[62,76,89],[25,36,47]])
def make(poly):
 mask=Image.new('L',I.size);ImageDraw.Draw(mask).polygon(poly,fill=255)
 aa=np.array(mask)
 rgb=src[:,:,:3].astype(float)
 chroma=rgb.max(2)-rgb.min(2)
 # Exact slate and neutral grid colors are not part of the art.
 is_blue=(rgb[:,:,2]>=rgb[:,:,1])&(rgb[:,:,1]>=rgb[:,:,0])&((rgb[:,:,2]-rgb[:,:,0])>8)&(chroma<45)
 aa[is_blue]=0
 r=I.copy();r.putalpha(Image.fromarray(aa));return r
layers={k:make(p) for k,p in spec.items()}
layers['grip']=make([(157,214),(170,213),(178,217),(179,228),(172,233),(159,232)])
layers['left_grip']=ImageEnhance.Brightness(layers['grip']).enhance(.72)
# Reuse the sword's own lacquer and gold pixels for the short visible handle.
handle=Image.new('RGBA',I.size); hd=ImageDraw.Draw(handle)
hd.line((166,220,181,235),fill=I.getpixel((184,235)),width=5)
hd.line((167,220,179,232),fill=I.getpixel((178,242)),width=2)
handle.alpha_composite(layers['sword']);layers['sword']=handle
ref_idle=clips['Sword_Idle'][0]
direction=sum((np.array(ref_idle['ball_'+s])-np.array(ref_idle['foot_'+s]))[:2] for s in ('l','r'))
direction=direction/np.linalg.norm(direction)
def xy(p,k):
 a=np.array(p[k]);return v(a[:2]@direction,-a[2])
def delta(p,k,ref):return xy(p,k)-xy(ref,k)
def wave(a,n):
 t=clamp(n,0,1)*(len(a)-1);i=int(t);j=min(i+1,len(a)-1);return {k:np.array(x)+(np.array(a[j][k])-x)*(t-i) for k,x in a[i].items()}
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
W,H=640,390
def put(dst,k,b,q,a=0,sc=1):
 inv=mat(-a)/sc; shift=b-inv@q
 data=(*inv[0],shift[0],*inv[1],shift[1])
 dst.alpha_composite(layers[k].transform((W,H),Image.Transform.AFFINE,data,Image.Resampling.BICUBIC))
def orient(dst,k,oa,ob,qa,qb):
 d=ob-oa;e=qb-qa;rot=ang(e)-ang(d)
 put(dst,k,oa,qa,rot,clamp(np.linalg.norm(e)/np.linalg.norm(d),.71,1.41) if k=='fore' else clamp(np.linalg.norm(e)/np.linalg.norm(d),.84,1.14))
# Foot geometry must be kept rigid: a low support foot is flat, not pivoted on the toe.
leg={'back':(v(111,251),v(113,278),v(106,302),311,'l'),'near':(v(137,249),v(145,278),v(142,304),316,'r')}
ground={}
for name,(hip,knee,ank,floor,side) in leg.items():
 ground[name]=layers[name+'_boot'].getbbox()[3]-1
walk=clips['Walk_Loop']
fwd={s:np.array([xy(p,'foot_'+s)[0] for p in walk]) for s in ('l','r')}
lo={s:min(xy(p,'ball_'+s)[1] for p in walk) for s in ('l','r')}
hi={s:max(xy(p,'ball_'+s)[1] for p in walk) for s in ('l','r')}
def unwrapfoot(p,s):
 return max(0.,hi[s]-xy(p,'ball_'+s)[1])
def knee_ik(a,c,l1,l2,flip):
 delta=c-a; d=clamp(float(np.linalg.norm(delta)),1,l1+l2-.01); u=delta/max(1.,float(np.linalg.norm(delta)))
 m=(l1*l1-l2*l2+d*d)/(2*d); z=math.sqrt(max(0,l1*l1-m*m));return a+u*m+v(u[1],-u[0])*z*flip
proof=[]; frames=[]
anchors={}; previous_contact={}; offsets={}
for n in range(132):
 t=n/20; mode='idle' if t<.65 else 'walk' if t<3.3 else 'attack' if t<4.95 else 'jump'
 if mode=='idle':name='Sword_Idle';phase=t/.65*.40
 elif mode=='walk':name='Walk_Loop';phase=((t-.65)/1.32)%1
 elif mode=='attack':name='Sword_Attack_Standing';phase=(t-3.3)/1.65
 else:name='Jump_Start' if t<5.77 else 'Jump_Land';phase=(t-4.95)/.82 if t<5.77 else (t-5.77)/.83
 p=wave(clips[name],phase); ref=clips[name][0]
 rootx=90+max(0,min(t-.65,2.65))*49
 body_y=clamp(delta(p,'pelvis',ref)[1]*125,-5,6)
 air=0
 if mode=='jump':
  # Vertical motion from the jump keyframes; minimum foot height separates support from launch.
  localup=max(0,xy(clips[name][0],'pelvis')[1]-xy(p,'pelvis')[1])
  air=clamp(localup*120,0,45)
  if name=='Jump_Land':air=max(0, (1-phase))*min(22,max(5,air+13))
 body=v(rootx,body_y-air)
 torso=clamp(delta(p,'spine_03',ref)[0]*.45,-.11,.11)
 rightw=delta(p,'hand_r',ref)
 hand=v(172,224)+body+v(clamp(rightw[0]*72,-28,46),clamp(rightw[1]*96,-67,28))*(.16 if mode=='walk' else 1)
 srcdir=xy(ref,'hand_r')-xy(ref,'lowerarm_r');dir2=xy(p,'hand_r')-xy(p,'lowerarm_r')
 rot=clamp(ang(dir2)-ang(srcdir),-2.8,2.8)
 if mode=='attack':
  if rot>math.pi:rot-=2*math.pi
  # Right wrist drives one sword and a shared grip point; no independent floating blade.
  blade_rot=clamp(-rot,-1.95,1.25)
 else:blade_rot=.18*clamp(rot,-1,1)
 frame=Image.new('RGBA',(W,H),(29,39,51,255));draw=ImageDraw.Draw(frame)
 draw.rectangle((0,269,W,H),fill=(51,62,75))
 for yy in (270,291,315,344,379):draw.line((0,yy,W,yy),fill=(78,90,101),width=1)
 for xx in range(-260,750,72):draw.line((xx,269,xx+int((xx-300)*.44),390),fill=(68,80,93),width=1)
 draw.ellipse((rootx+91,307,rootx+174,323),fill=(27,36,46))
 draw.text((16,13),{'idle':'BEKLEME','walk':'YÜRÜYÜŞ','attack':'ÇİFT EL KILIÇ','jump':'ZIPLAMA'}[mode],font=font,fill=(255,218,152))
 draw.text((16,37),'M1  •  FBX kemikleri + 2.5D kaplama  •  test sahnesi',font=small,fill=(208,215,224))
 meta={'frame':n,'clip':name,'support':{},'sword_rotate_deg':round(math.degrees(blade_rot),2)}
 put(frame,'cape',v(92,191),v(92,191)+body,torso*.5)
 for label in ('back','near'):
  h,k,a,floor,side=leg[label];hip=h+body
  if mode=='walk':
   span=max(fwd[side])-min(fwd[side]);left=unwrapfoot(p,side);low=left<.045
   shift=(xy(p,'foot_'+side)[0]-np.mean(fwd[side]))/max(.01,span)*43
   lift=clamp((left-.032)*115,0,24)
   angle=0 if low else clamp((xy(p,'ball_'+side)[1]-xy(p,'foot_'+side)[1]-(xy(ref_idle,'ball_'+side)[1]-xy(ref_idle,'foot_'+side)[1]))*1.8,-.32,.32)
   ankle=a+v(rootx+shift,-lift)
   if low:
    if not previous_contact.get(label):anchors[label]=float(ankle[0]+offsets.get(label,0))
    offsets[label]=anchors[label]-float(ankle[0]);ankle[0]=anchors[label]
    ankle[1]=a[1]+floor-ground[label]
   else:
    offsets[label]=offsets.get(label,0)*.58;ankle[0]+=offsets[label]
   previous_contact[label]=low
   kn=knee_ik(hip,ankle,float(np.linalg.norm(k-h)),float(np.linalg.norm(a-k)),1)
  elif mode=='jump':
   low=air<.6;angle=0;ankle=a+v(rootx+clamp(delta(p,'foot_'+side,ref)[0]*40,-7,7),floor-ground[label]-air);kn=k+body+v(clamp(delta(p,'calf_'+side,ref)[0]*45,-9,9),0)
  else:
   low=True;angle=0;ankle=a+v(rootx,floor-ground[label]);kn=k+body*.38+v(rootx*.62,0)
  orient(frame,label+'_thigh',h,k,hip,kn);orient(frame,label+'_shin',k,a,kn,ankle);put(frame,label+'_boot',a,ankle,angle)
  meta['support'][label]={'contact':bool(low),'sole_y':round(float(ankle[1]-a[1]+ground[label]),3),'target':floor,'x':round(float(ankle[0]),3),'toe_angle':round(math.degrees(angle),3)}
 # Hips and torso sit in front of upper leg roots. Head overlays the lowered shoulder only at the neck.
 put(frame,'body',v(122,241),v(122,241)+body,torso)
 put(frame,'shoulder',v(110,179),v(106,186)+body,torso+.045)
 put(frame,'head',v(133,158),v(135,155)+body,torso*.35)
 # Arm and forearm follow the wrist. Source elbow provides the expected bend direction.
 shoulder=v(124,200)+body
 elbow0=v(139,221)
 elbow=knee_ik(shoulder,hand,26,32,-1) if mode=='attack' else elbow0+body+(hand-(v(172,224)+body))*.4
 orient(frame,'upper',v(123,200),elbow0,shoulder,elbow)
 orient(frame,'fore',elbow0,v(156,225),elbow,hand+(elbow-hand)*.25)
 left_hand=hand+mat(blade_rot)@v(-5,-5)
 if mode=='attack':
  left_elbow=v(127,211)+body+delta(p,'lowerarm_l',ref)*36
  orient(frame,'fore',elbow0,v(156,225),left_elbow,left_hand+(left_elbow-left_hand)*.25)
 put(frame,'left_grip',v(172,224),left_hand,blade_rot,.77)
 put(frame,'sword',v(176,232),hand+mat(blade_rot)@v(4,8),blade_rot)
 meta['grip_distance']=round(float(np.linalg.norm(left_hand-hand)),3)
 # near glove is redrawn on top of the grip via faithful fragment, not a second weapon.
 put(frame,'grip',v(172,224),hand,blade_rot*.6)
 draw=ImageDraw.Draw(frame);draw.text((16,367),name+'  |  Quaternius FBX  |  '+str(P['bones'])+' kemik',font=small,fill=(207,216,226))
 proof.append(meta);frames.append(frame.convert('RGB'))
for m in proof:
 for d in m['support'].values():
  if d['contact'] and m['clip']=='Walk_Loop':assert abs(d['sole_y']-d['target'])<.001 and d['toe_angle']==0
for x,y in zip(proof,proof[1:]):
 if x['clip']==y['clip']=='Walk_Loop':
  for k in leg:
   xx,yy=x['support'][k],y['support'][k]
   if xx['contact'] and yy['contact']:assert xx['x']==yy['x']
assert all(any(f['support'][k]['contact'] for f in proof if f['clip']=='Walk_Loop') for k in leg)
assert all(any(not f['support'][k]['contact'] for f in proof if f['clip']=='Walk_Loop') for k in leg)
sheet=Image.new('RGB',(960,585))
frames[80].crop((280,140,575,330)).resize((590,380)).save(out/'swing.png')
for ix,n in enumerate((5,24,40,50,80,112)):sheet.paste(frames[n].resize((320,195),Image.Resampling.LANCZOS),(ix%3*320,ix//3*195))
sheet.crop((0,0,960,390)).save(out/'kontrol.jpg',quality=91)
frames[0].save(out/'Arena_Forge_M1_FBX_25D.gif',save_all=True,append_images=frames[1:],duration=50,loop=0,optimize=True,disposal=2)
(out/'denetim.json').write_text(json.dumps({'frames':len(frames),'motion_fbx_sha256':P['sha'],'bone_count':P['bones'],'source_sha256':hashlib.sha256((base/'reference.png').read_bytes()).hexdigest(),'tracks':proof},indent=1))
print('Rendered',len(frames),'frames',direction)
