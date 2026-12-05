import json,math
from pathlib import Path
H=Path(__file__).parent; J=json.loads((H/'kay-samples.json').read_text())
assert J['fps']==30 and J['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca'
C=lambda a,l,h:max(l,min(a,h))
S={
 'normal':('Melee_1H_Attack_Slice_Diagonal',[(-1,1,0,24),(-.8,4,.4,8),(-.63,7,.72,-33),(-.45,9,.96,-50),(-.25,11,1,-44),(-.1,14,1,-8),(0,16,1,22),(.18,18,.93,48),(.38,22,.73,52),(.59,25,.51,40),(.79,28,.29,31),(1,31,0,24)]),
 'root':('Melee_2H_Attack_Stab',[(-1,1,0,24),(-.85,4,.42,11),(-.69,7,.74,-43),(-.52,9,.92,-72),(-.35,10,1,-79),(-.20,12,1,-61),(-.09,14,1,8),(0,17,1,64),(.15,21,.95,72),(.34,24,.84,65),(.55,31,.61,58),(.75,37,.32,44),(1,49,0,24)])
}
out={}
for k,(clip,rows) in S.items():
 f=J['actions'][clip]['values'];b=f[0];out[k]=[]
 for t,i,w,angle in rows:
  a=f[i-1]
  def D(n,q):return (a[n][q]-a['hips'][q])-(b[n][q]-b['hips'][q])
  vx,vy,vz=a['basis.r'][1]
  ang=angle+C(math.degrees(math.atan2(vz,abs(vy)+.05))*.10,-6,6)*w
  if k=='root':
   x=82+21*w+C(-D('handslot.r',1)*34,-13,19)
   y=160-35*w+C(-D('handslot.r',2)*45,-10,6)
   join=w*max(0,1-abs(t-.09)/.97)*.86
   xx=178*(1-join)+(x+16+C(-D('handslot.l',1)*11,-5,6))*join
   yy=162*(1-join)+(y-2+C(-D('handslot.l',2)*19,-9,7))*join
  else:
   x=82+C(D('handslot.r',1)*40,-18,27);y=160+C(-D('handslot.r',2)*55,-19,9)
   xx=178+C(-D('handslot.l',1)*11,-9,12);yy=162+C(-D('handslot.l',2)*18,-11,7)
  dy=C((b['hips'][2]-a['hips'][2])*28,0,7)
  lean=C(-D('chest',1)*46,-5,12)
  out[k].append([round(z,6) for z in (t,x,y,ang,xx,yy,dy,lean,w,i)])
(H/'keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
