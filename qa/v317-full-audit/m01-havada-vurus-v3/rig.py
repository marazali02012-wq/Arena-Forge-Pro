import math,sys,json,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
D=Path(sys.argv[1]); O=D/'air'/'render';O.mkdir(exist_ok=True,parents=True)
data=json.loads((D/'poses.json').read_text()); clips=data['clips']
blockpath=D/'block.json'; guard=json.loads(blockpath.read_text()) if blockpath.exists() else None
if guard:
 clips['Sword_Block']=guard['clips']['Sword_Block']
air=json.loads((D/'air'/'aerial.json').read_text())
assert air['bones']==65 and air['sha']==guard['sha'] and len(air['clips']['Sword_Aerial_A'])>=8 and len(air['clips']['Sword_Aerial_A_Rec'])>=8
clips['Sword_Aerial_A']=air['clips']['Sword_Aerial_A'] + air['clips']['Sword_Aerial_A_Rec'][1:]
W,H=576,345; GROUND=288; FPS=20
def v(x,y):return np.array((x,y),float)
def angle(a):return math.atan2(a[1],a[0])
def R(a):return np.array(((math.cos(a),-math.sin(a)),(math.sin(a),math.cos(a))))
def clamp(x,a,b):return min(b,max(a,x))
def norm(x):return float(np.linalg.norm(x))
def unit(x):return x/max(.00001,norm(x))
def blend(x,y,t):return x*(1-t)+y*t
I={}
for k,sz in {'helmet':(52,64),'chest':(67,70),'pelvis':(65,48),'shoulder_R':(38,31),'shoulder_L':(34,28),'upperArm_R':(25,46),'upperArm_L':(23,44),'lowerArm_R':(29,42),'lowerArm_L':(27,40),'hand_R':(21,17),'hand_L':(20,16),'neck':(37,20),'thigh_R':(33,51),'thigh_L':(31,51),'shin_R':(30,52),'shin_L':(28,51),'foot_R':(40,28),'foot_L':(37,27),'sword':(100,107),'cape_side':(59,98),'cape_back':(69,94),'knee':(22,21)}.items():
 src=Image.open(D/'parts'/f'{k}.png').convert('RGBA')
 if k.startswith('thigh_'):
  src=src.crop((0,0,src.width,round(src.height*.73)))
 I[k]=src.resize(sz,Image.Resampling.LANCZOS)
def point(k,ax=.5,ay=.5):
 im=I[k];return v(im.width*ax,im.height*ay)
def paint(dst,k,a,q,t=0,s=1.):
 im=I[k]; M=R(t)*s
 if abs(t)<1e-8 and abs(s-1)<1e-8:
  dst.alpha_composite(im,tuple(np.round(q-a).astype(int)));return
 corners=np.array(((-1,-1),(im.width+1,-1),(-1,im.height+1),(im.width+1,im.height+1)))
 xy=(corners-a)@M.T+q
 p0=np.floor(xy.min(axis=0)).astype(int); e=np.ceil(xy.max(axis=0)).astype(int)
 Mi=R(-t)/s;off=a+Mi@(p0-q)
 dst.alpha_composite(im.transform(tuple(e-p0),Image.Transform.AFFINE,(*Mi[0],off[0],*Mi[1],off[1]),Image.Resampling.BICUBIC),tuple(p0))
def seg(dst,k,aa,bb,p,q):
 a=point(k,*aa);b=point(k,*bb)
 s=norm(q-p)/norm(b-a)
 if not (.53 if k.startswith(('thigh','shin')) else .63)<s<1.56: raise ValueError((k,s))
 paint(dst,k,a,p,angle(q-p)-angle(b-a),s)
def ik(p,q,A,B,sign):
 d=max(.001,norm(q-p)); x=(A*A-B*B+d*d)/(2*d); u=unit(q-p)
 return p+u*x+v(-u[1],u[0])*sign*math.sqrt(max(0,A*A-x*x))
def ikpole(p,q,A,B,w):
 a=ik(p,q,A,B,-1); b=ik(p,q,A,B,1)
 return a if norm(a-w)<norm(b-w) else b
idle=clips['Sword_Idle'][0]
basis=sum((np.array(idle['ball_'+s])-np.array(idle['foot_'+s]))[:2] for s in 'lr')
basis=unit(basis)
gb=unit(sum((np.array(clips['Sword_Block'][0]['ball_'+s])-clips['Sword_Block'][0]['foot_'+s])[:2] for s in 'lr')) if guard else basis
def xy(p,k):
 a=np.array(p[k]);return v(float(a[:2]@(gb if p.get('_guard',False) else basis)),-a[2])
def delta(p,b,ref):return xy(p,b)-xy(ref,b)
def sample(clip,f):
 a=clips[clip]; f=clamp(f,0,1)*(len(a)-1);i=int(f);j=min(i+1,len(a)-1)
 x={k:blend(np.array(value),np.array(a[j][k]),f-i) for k,value in a[i].items()}
 if clip in ('Sword_Block','Sword_Aerial_A'):return dict(x,_guard=True),dict(a[0],_guard=True)
 return x,a[0]
lo={s:min(p['ball_'+s][2] for p in clips['Walk_Loop']) for s in 'lr'}
mx={s:np.mean([xy(p,'foot_'+s)[0] for p in clips['Walk_Loop']]) for s in 'lr'}
SWORD_1=point('sword',.249,.754);SWORD_2=point('sword',.135,.855)
SWORD_NORMAL=angle(SWORD_1-SWORD_2)
SWORD_LEN=norm(SWORD_1-SWORD_2)
sy,sx=np.where(np.array(I['sword'])[:,:,3]>65);SWORD_PIX=np.stack((sx,sy),axis=1)
feet={s:I['foot_'+s].getbbox()[3]-1 for s in 'LR'}
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F=lambda s:ImageFont.truetype(FONT,s)
bg=Image.new('RGBA',(W,H),(21,29,40,255));g=ImageDraw.Draw(bg)
g.rounded_rectangle((10,10,W-10,H-10),radius=15,outline=(51,64,80),width=1)
g.polygon([(35,288),(W-35,288),(W-10,306),(10,306)],fill=(30,45,58))
g.line((32,289,W-32,289),fill=(75,92,103),width=1)
for x in range(73,540,44):g.line((x,289,x-8,303),fill=(47,59,70))
g.text((27,20),'ARENA FORGE PRO   /   M01',font=F(13),fill=(224,194,130))
g.text((27,34),'65 kemikli kaynak  •  parçalı 2.5D deneme',font=F(11),fill=(157,174,192))
# All clip sources are exact names; guarded stance uses overlay only when no verified block exists.
MOVES={'idle':'Sword_Idle','walk':'Walk_Loop','attack':'Sword_Attack_Standing','hurt':'Hit_Chest',
       'defend':'Sword_Idle','jump':'Jump_Start','aerial':'Sword_Aerial_A','land':'Jump_Land'}
if guard:MOVES['defend']='Sword_Block'
LABEL={'idle':'BEKLEME','walk':'YÜRÜYÜŞ','attack':'İKİ ELLİ KILIÇ','hurt':'DARBE ALMA','defend':'SAVUNMA','jump':'ZIPLAMA','aerial':'HAVADA KILIÇ VURUŞU','land':'İNİŞ'}
def curve(f,keys):
 for (a,x),(b,y) in zip(keys,keys[1:]):
  if f<=b:
   q=clamp((f-a)/(b-a),0,1);q=q*q*(3-2*q);return blend(x,y,q)
 return keys[-1][1]
GLV_PALM=(.57,.53); GLV_CUFF=(.17,.54)
def glove_angle(phi,s):return phi+(.20 if s=='L' else .36)
def glove_wrist(phi,s,palm):
 k='hand_'+s
 return palm + R(glove_angle(phi,s))@(point(k,*GLV_CUFF)-point(k,*GLV_PALM))
def position(mode,t,xd,anchors):
 clip=MOVES[mode]; p,ref=sample(clip,t)
 a=delta(p,'pelvis',ref);h=delta(p,'Head',ref)
 by=clamp(a[1]*53,-4,11); climb=0.
 if mode=='jump':
  climb=curve(t,[(0,0),(.21,0),(.46,12),(.73,19),(1,24)])
 if mode=='aerial':
  climb=curve(t,[(0,24),(.43,41),(.61,39),(1,24)])
 if mode=='land':
  climb=curve(t,[(0,24),(.23,0),(1,0)])
  by=clamp(a[1]*35,0,11)
 pelvis=v(xd+clamp(a[0]*33,-5,13),206+by-climb)
 lean=clamp((h[0]-a[0])*.85,-.24,.27)
 if mode=='hurt':lean=-clamp(h[0]*1.5,0,.26)
 chest=pelvis+R(lean)@v(0,-39)
 head=chest+R(lean)@v(3,-43)
 neck=chest+R(lean)@v(1,-29)
 legs={}
 for s,bs,dep in [('L','l',-5),('R','r',3)]:
  hip=pelvis+v(dep,1)
  fy=GROUND+(0 if s=='R' else -4)
  x=xd+(-11 if s=='L' else 9)
  y=fy-feet[s]+point('foot_'+s,.36,.25)[1]
  lift=0;floor=(climb<=.0001);rot=0
  if mode=='walk':
   step=max(0,p['ball_'+bs][2]-lo[bs])
   x=xd+dep+(xy(p,'foot_'+bs)[0]-mx[bs])*74
   floor=step<.045
   lift=max(0,(step-.03)*83)
   if floor:
    lift=0
    if s not in anchors:anchors[s]=x
    x=anchors[s]
   else:
    anchors.pop(s,None)
    rot=clamp((p['ball_'+bs][2]-p['foot_'+bs][2]+.095)*1.15,-.16,.24)
  if mode in ('jump','aerial','land'):
   x+=clamp(delta(p,'foot_'+bs,ref)[0]*37,-13,15)
   lift=climb
   if mode in ('jump','aerial'):lift+=clamp(delta(p,'foot_'+bs,ref)[1]*-22,0,8)*min(1,climb/14)
  if mode in ('attack','defend','hurt'):
   x+=(-8 if s=='L' else 9)
  ankle=v(x,y-lift)
  # Reproject the actual thigh/calf pose, then limit the forward knee silhouette on short legs.
  # The preceding constant-radius IK always used the deepest forward-facing bend, even during idle.
  axis=unit(ankle-hip); front=v(axis[1],-axis[0])
  raw_hip=xy(p,'thigh_'+bs);raw_knee=xy(p,'calf_'+bs);raw_ankle=xy(p,'foot_'+bs)
  src_axis=unit(raw_ankle-raw_hip);src_front=v(src_axis[1],-src_axis[0])
  flex=max(0,float((raw_knee-raw_hip)@src_front))
  bend=clamp(3+flex*(42 if mode=='walk' else 31),3,13.5 if mode=='walk' else 11)
  knee=hip+(ankle-hip)*.51+front*bend
  legs[s]=(hip,knee,ankle,rot,floor,fy)
 sh={'L':chest+R(lean)@v(11,-7),'R':chest+R(lean)@v(-19,-8)}
 rw=delta(p,'hand_r',ref);lw=delta(p,'hand_l',ref)
 grip=chest+v(36,26)+v(clamp((rw[0]+.27*lw[0])*36,-14,28),clamp((rw[1]+.2*lw[1])*62,-36,21))
 phi=-.40
 if mode=='walk':grip=chest+v(35,25)+v(clamp((rw[0]+lw[0])*6,-3,3),clamp((rw[1]+lw[1])*8,-2,2))
 if mode=='attack':
  # Corrective grip axis and two-hand retarget, driven by the FBX wrist track.
  phi=curve(t,[(0,-.40),(.15,-1.15),(.26,-1.30),(.43,.13),(.63,-.12),(1,-.4)])
  grip+=v(curve(t,[(0,0),(.18,7),(.33,10),(.60,2),(1,0)]),curve(t,[(0,0),(.18,-9),(.35,-4),(.52,0),(1,0)]))
 if mode=='defend':
  w=math.sin(math.pi*t)**.8
  if guard:
   grip=chest+v(32+clamp((rw[0]+lw[0])*26,-9,10),25+clamp((rw[1]+lw[1])*44,-28,6))
   phi=-.41-.71*w
   grip+=v(7*w,0)
  else:grip=chest+v(34,24-28*w);phi=-.4-1.06*w
 if mode=='hurt':grip+=v(-clamp(h[0]*40,0,9),0)
 if mode in ('jump','aerial','land'):phi=-.36+clamp(rw[1]*.85,-.8,.3)
 if mode=='aerial':
  # AERIAL clip's wrists and torso drive the motion; phase-correct the sword socket for this two-hand design.
  phi=curve(t,[(0,-.86),(.22,-1.37),(.39,-1.16),(.54,.31),(.66,.33),(.81,.08),(1,-.36)])
  grip+=v(curve(t,[(0,0),(.25,4),(.53,11),(.84,6),(1,0)]),curve(t,[(0,0),(.25,-9),(.57,3),(1,0)]))
 # Poles from FBX elbows; repeated foot lock and hilt share are explicit constraints.
 phi=clamp(phi,-2.15,.45)
 for _ in range(8):
  ha=(SWORD_PIX-SWORD_1)@R(phi-SWORD_NORMAL).T
  grip[1]=max(grip[1],57-ha[:,1].min())
  pts={'R':grip-v(math.cos(phi),math.sin(phi))*SWORD_LEN,'L':grip}
  for s in ('R','L'):
   d=pts[s]-sh[s]
   if norm(d)>66:grip-=d*(1-66/norm(d))
 pts={'R':grip-v(math.cos(phi),math.sin(phi))*SWORD_LEN,'L':grip}
 arms={}
 for s,palm in pts.items():
  # Cuff and palm are anchored on the same glove-to-sword transform. No aim-by-shoulder rotation.
  wrist=glove_wrist(phi,s,palm)
  source=delta(p,'lowerarm_'+s.lower(),ref)
  elbow=ikpole(sh[s],wrist,35,35,sh[s]+v(15+source[0]*26,27+clamp(source[1]*35,-9,15)))
  arms[s]=(sh[s],elbow,wrist,palm)
 return clip,chest,head,neck,pelvis,lean,legs,arms,grip,phi,climb
def render(mode,t,x,flip,anchors):
 clip,chest,head,neck,p,lean,legs,arms,grip,phi,climb=position(mode,t,x,anchors)
 layer=Image.new('RGBA',(W,H))
 paint(layer,'cape_side',point('cape_side',.72,.10),chest+v(-14,-19),lean*.40+.04*math.sin(t*6.28))
 def limb(s):
  hip,k,ank,rot,contact,fy=legs[s];r='_'+s
  seg(layer,'thigh'+r,(.49,.12),(.56,.91),hip,k)
  paint(layer,'knee',point('knee'),k,0,.71)
  seg(layer,'shin'+r,(.56,.10),(.50,.88),k,ank)
  paint(layer,'foot'+r,point('foot'+r,.36,.25),ank,rot)
 limb('L')
 def arm(s):
  sh,e,w,g=arms[s];r='_'+s
  seg(layer,'upperArm'+r,(.5,.095),(.5,.90),sh,e)
  paint(layer,'knee',point('knee'),e,.0,.71)
  seg(layer,'lowerArm'+r,(.5,.07),(.5,.94),e,w)
 arm('L')
 limb('R')
 paint(layer,'pelvis',point('pelvis',.48,.36),p,lean*.34)
 paint(layer,'chest',point('chest',.48,.45),chest,lean)
 paint(layer,'neck',point('neck',.5,.55),neck,lean)
 for s in ('L',):
  sh=arms[s][0]
  paint(layer,'shoulder_'+s,point('shoulder_'+s,.49,.64),sh+v(0,2),clamp(lean,-.15,.15))
 paint(layer,'helmet',point('helmet',.49,.59),head,lean*.64)
 arm('R')
 # Same socket and orientation produce two fixed grip locations.
 paint(layer,'sword',SWORD_1,grip,phi-SWORD_NORMAL)
 for s in ('L','R'):
  sh,el,w,palm=arms[s]
  paint(layer,'hand_'+s,point('hand_'+s,*GLV_PALM),palm,glove_angle(phi,s))
 # Foreground pauldron hides only shoulder attachment, never the vizor.
 paint(layer,'shoulder_R',point('shoulder_R',.52,.64),arms['R'][0]+v(0,4),lean*.42)
 if flip:layer=layer.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 box=layer.getbbox();assert box and 14<box[0]<box[2]<W-14 and 39<box[1]<box[3]<=GROUND+2, (mode,t,box)
 canvas=bg.copy(); g=ImageDraw.Draw(canvas)
 x=W-x if flip else x
 g.ellipse((x-30,285,x+34,295),fill=(14,22,33))
 canvas.alpha_composite(layer)
 g.text((26,313), (LABEL[mode]+('  SOL' if flip else '  SAĞ')), font=F(14), fill=(207,221,230))
 if mode=='defend' and not guard:g.text((396,315),'UYARLAMA', font=F(11),fill=(232,201,134))
 foot={}
 for s,(hip,k,ank,rot,contact,fy) in legs.items():
  pt=point('foot_'+s,.36,.25);sole=ank[1]+feet[s]-pt[1]
  foot[s]=[bool(contact),round(float(ank[0]),4),round(float(sole),4),fy,round(math.degrees(rot),4)]
 r={'clip':clip,'mode':mode,'bbox':box,'foot':foot,'gripError':round(max(norm(arms['L'][3]-grip),norm(arms['R'][3]-(grip-v(math.cos(phi),math.sin(phi))*SWORD_LEN))),8),'knee_projection':{s:round(float((j[1]-j[0]-(j[2]-j[0])*.51)@v(unit(j[2]-j[0])[1],-unit(j[2]-j[0])[0])),3) for s,j in legs.items()},'cuffError':round(max(norm(a[2]-glove_wrist(phi,s,a[3])) for s,a in arms.items()),8),'gloveAngleRelative':[round(glove_angle(phi,s)-phi,6) for s in 'LR'],'phi':round(phi,5),'height':round(climb,3)}
 return canvas.convert('RGB'),r
def seq(mode,n,x0=268,flip=False,cycles=1):
 out=[];proof=[];a={}
 for k in range(n*cycles):
  t=(k%n)/max(1,n-1)
  x=x0+k*2.65 if mode=='walk' else x0
  # x is kept in world coordinates for foot locking even on reflected display
  frame,row=render(mode,t,x,flip,a);out.append(frame);proof.append(row)
 return out,proof
def save(key,fr,rows):
 f=O/f'M01_{key}.gif'
 fr[0].save(f,save_all=True,append_images=fr[1:],duration=50,loop=0,disposal=2,optimize=True)
 z=Image.open(f)
 for j in range(z.n_frames): z.seek(j);z.load()
 return {'gif':f.name,'frames':z.n_frames,'input_frames':len(fr),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size,'rows':rows}
def preview():
 scenes=[('idle',20,225,False,1),('walk',22,225,False,2),('walk',22,237,True,2),('attack',27,225,False,1),('defend',20,225,False,1),('hurt',15,225,False,1),('jump',10,225,False,1),('aerial',17,225,False,1),('land',14,225,False,1),('idle',14,225,False,1)]
 # mirror walks begin with x=210 after screen reflection for the rightward stage, then return
 proofs=[];renders=[]; allfiles=[]
 start=0
 for mode,n,x,flip,cy in scenes:
  frame,rows=seq(mode,n,x,flip,cy)
  renders.append((mode,flip,frame,rows));proofs.append(rows)
  start+=len(frame)
 report={}
 for i in (0,1,3,4,5):
  label,_,frame,rows=renders[i];report[label]=save(label,frame,rows)
 report['jump_land']=save('jump_land',renders[6][2]+renders[7][2]+renders[8][2],proofs[6]+proofs[7]+proofs[8])
 target=[k for i in renders for k in i[2]]
 report['savas']=save('savas',target,[r for m in proofs for r in m])
 crop=Image.new('RGB',(960,540))
 samples=[(0,4),(1,4),(1,12),(3,5),(3,12),(5,6),(7,3),(7,9),(8,6)]
 for i,(j,k) in enumerate(samples):crop.paste(renders[j][2][k].resize((320,180),Image.Resampling.LANCZOS),((i%3)*320,(i//3)*180))
 crop.save(O/'Kareler.jpg',quality=88)
 assert all(r['gripError']<1e-6 and r['cuffError']<1e-6 and r['gloveAngleRelative']==[.20,.36] for group in proofs for r in group)
 flight=proofs[7]
 assert all(r['clip']=='Sword_Aerial_A' and all(not v[0] for v in r['foot'].values()) for r in flight)
 assert max(r['phi'] for r in flight)-min(r['phi'] for r in flight)>1.55
 assert any(r['height']>31 and r['phi']>.25 for r in flight)
 for group in (proofs[1],proofs[2]):
  for s in ('L','R'):
   pairs=[(a['foot'][s],b['foot'][s]) for a,b in zip(group,group[1:]) if a['foot'][s][0] and b['foot'][s][0]]
   assert len(pairs)>7
   assert all(a[1]==b[1] and a[2]==a[3] and b[2]==b[3] and a[4]==b[4]==0 for a,b in pairs)
 out={'source_hash':data['sha'],'source_bones':data['bones'],'aerial_source':air['sha'],'rig_parts':sorted(I),'motion':MOVES,'defend_note':(('UAL2 actual Sword_Block GLB: '+guard['sha']) if guard else 'manual guard overlay on Sword_Idle; source pack 1 has no matching defend'),'files':report}
 (O/'report.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print([(k,v['frames'],v['bytes']) for k,v in report.items()])
if len(sys.argv)>2 and sys.argv[2]=='frames':
 for m,t in [('idle',.0),('walk',.28),('attack',.24),('attack',.46),('defend',.5),('jump',.5),('aerial',.34),('aerial',.56),('land',.25)]:
  f,r=render(m,t,240,False,{});f.save(O/(f'{m}-{t}.png'));print(r)
elif len(sys.argv)>2 and sys.argv[2]=='still':
 f,r=render('idle',.0,268,False,{});f.save(O/'still.png');print(r)
else:preview()
