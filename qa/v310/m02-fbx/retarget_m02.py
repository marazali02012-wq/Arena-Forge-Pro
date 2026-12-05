import json,math
from pathlib import Path
j=json.loads(Path('source-m02.json').read_text())
def a(p,q):return math.degrees(math.atan2(q[1]-p[1],q[2]-p[2]))
def clip(n,i):return j[n]['frames'][i-1]
block='Shield_OneShot';hit='Shield_Dash';first=clip(block,1);origin=first['pelvis']
def relative(f,k,axis):return f[k][axis]-f['pelvis'][axis]
def clamp(n,l,r):return max(l,min(r,n))
spec=[(-.62,block,1,0),(-.53,block,3,.66),(-.44,block,5,1),(-.32,block,7,1),(-.21,block,11,1),(-.13,block,16,1),(-.07,block,19,1),(0,hit,5,1),(.045,hit,8,1),(.10,hit,13,.95),(.16,hit,18,.81),(.22,hit,23,.55),(.275,hit,28,.28),(.325,hit,34,0)]
keys=[]
for t,name,i,w in spec:
 f=clip(name,i)
 df=lambda k,o:relative(f,k,o)-relative(first,k,o)
 sx=clamp(df('hand_l',1)*40,-12,25);sy=clamp(-df('hand_l',2)*54,-24,8)
 rx=clamp(df('hand_r',1)*31,-14,12);ry=clamp(-df('hand_r',2)*32,-17,6)
 s=f['upperarm_l'];l=f['hand_l'];s0=first['upperarm_l'];l0=first['hand_l']
 # Plate follows the raised left forearm, but the flat source is not spun edge-on.
 plate=clamp((a(s,l)-a(s0,l0))*.64,-16,19)
 h=f['pelvis']; ds=clamp((origin[2]-h[2])*32,0,13)
 lean=clamp((a(h,f['spine_03'])-a(origin,first['spine_03']))*.70,-13,20)
 keys.append([t,sx,sy,rx,ry,plate,ds,lean,w])
fl=[]
rows=j['Hit_B']['frames'];zero=rows[-1]
for i,f in enumerate(rows):
 # KayKit faces world -Y; source backward arch and wrist lift, no source root motion.
 yaw=a(f['hips'],f['chest'])-a(zero['hips'],zero['chest'])
 head=a(f['chest'],f['head'])-a(zero['chest'],zero['head'])
 up=lambda s:clamp((f['wrist.'+s][2]-zero['wrist.'+s][2])*145,0,27)
 fl.append([i/(len(rows)-1),clamp(-yaw*1.7,-24,16),clamp((yaw-head)*1.8,-18,18),up('l'),up('r')])
Path('m02-keys.json').write_text(json.dumps({k:[[round(x,4) for x in r] for r in z] for k,z in [('guard',keys),('react',fl)]},separators=(',',':'))+'\n')
