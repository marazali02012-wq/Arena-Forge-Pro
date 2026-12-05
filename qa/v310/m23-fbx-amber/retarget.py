import json,math
from pathlib import Path
h=Path(__file__).parent
out={}
for file,n,start,end in [('step-kay','Dodge_Forward',0,12),('kay-guard','Melee_Block_Hit',0,32),('sword-ual1','Sword_Attack',11,42)]:
 d=json.loads((h/(file+'.json')).read_text())
 v=d['actions'][n];f=v.get('values',v.get('frames'))
 kay='hips' in f[0]
 def pull(z):
  hip=z['hips' if kay else 'pelvis'];head=z['head' if kay else 'Head'];arm=z['wrist.l' if kay else 'hand_r']
  return (math.atan2((hip[1]-head[1])*(1 if kay else -1),head[2]-hip[2]),head[2],arm[2]-hip[2])
 init=pull(f[0]);raw=[pull(x) for x in f];out[n]=[]
 for j in range(33):
  i=start+(end-start)*j/32;a=math.floor(i);b=min(len(raw)-1,a+1);t=i-a
  p=[x+(y-x)*t for x,y in zip(raw[a],raw[b])]
  fade=min(1,(32-j)/4)
  out[n].append([round(max(-.16,min(.16,(x-q)*c*fade)),4) for x,q,c in zip(p,init,(1.22,-.80,-.40))])
(h/'keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
