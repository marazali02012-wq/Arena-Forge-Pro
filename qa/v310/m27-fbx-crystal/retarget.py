from pathlib import Path
import sys,json
src,dst=map(Path,sys.argv[1:]);s=json.loads(src.read_text())
assert s['fps']==30 and s['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
K={}
for name,clip in [('guard','Idle_Shield_Loop'),('break','Idle_Shield_Break')]:
 a=s['actions'][clip]['frames'];all=[]
 for i,f in enumerate(a):
  p=f['pelvis'];p0=a[0]['pelvis'];sp=f['spine_03'];lh=f['hand_l'];rh=f['hand_r']
  if name=='guard':
   lx=96+lh[1]*29;ly=169-(lh[2]-.99)*84;rx=181+rh[1]*16;ry=173-(rh[2]-.95)*32
   dy=5+(p0[2]-p[2])*55;lean=-2+(sp[1]-p[1])*19;weight=.47
  else:
   lx=96+lh[1]*37;ly=169-(lh[2]-.99)*92;rx=181+rh[1]*33;ry=173-(rh[2]-.95)*48
   dy=5+(p0[2]-p[2])*105;lean=(sp[1]-p[1])*70;weight=.57*min(1,(len(a)-1-i)/10)
  all.append([round(n,5) for n in (i,lx,ly,0,rx,ry,dy,lean,weight)])
 K[name]=all
dst.write_text(json.dumps(K,separators=(',',':'))+'\n')
