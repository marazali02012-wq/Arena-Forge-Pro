from pathlib import Path
import json,math
H=Path(__file__).parent
U=json.loads((H/'ual-samples.json').read_text())
K=json.loads((H/'kay-samples.json').read_text())
assert U['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
assert K['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca'
assert U['fps']==K['fps']==30
C=lambda x,l,h:max(l,min(x,h))
S={
 'normal':[(-1,1,0),(-.83,3,.42),(-.63,5,.74),(-.45,6,.94),(-.25,8,1),(-.10,10,1),(0,13,1),(.18,15,1),(.36,5,.84),(.58,9,.63),(.77,13,.34),(1,19,0)],
 'nova':[(-1,1,0),(-.84,4,.4),(-.68,7,.67),(-.51,10,.88),(-.35,13,1),(-.22,16,1),(-.10,20,1),(0,25,1),(.17,29,.96),(.36,34,.81),(.58,40,.55),(.78,51,.27),(1,73,0)]
}
out={}
for k,rows in S.items():
 out[k]=[]
 for t,i,w in rows:
  if k=='normal':
   n='Melee_Hook' if t<=.18 else 'Melee_Hook_Rec'
   f=U['actions'][n]['frames'];a,b=f[i-1],U['actions']['Melee_Hook']['frames'][0]
   def d(n,q):return (a[n][q]-a['pelvis'][q])-(b[n][q]-b['pelvis'][q])
   x=55+C(d('hand_r',1)*43-d('hand_r',0)*12,-10,39);y=141+C(-d('hand_r',2)*38,-24,15)
   xr=172+C(d('hand_l',1)*14,-10,14);yr=138+C(-d('hand_l',2)*13,-10,10)
   h=C((b['pelvis'][2]-a['pelvis'][2])*38,0,7);lean=C(d('spine_03',1)*42,-6,13)
   angle=C(d('hand_l',2)*20,-9,8)
  else:
   f=K['actions']['Melee_2H_Attack_Spin']['values'];a,b=f[i-1],f[0]
   def d(n,q):return (a[n][q]-a['hips'][q])-(b[n][q]-b['hips'][q])
   pull=28*w*max(0,1-abs(t+.35)/.68)
   x=55+pull+C(-d('handslot.r',1)*19,-12,21);y=141+C(-d('handslot.r',2)*60,-24,12)
   xr=172-pull*.58+C(-d('handslot.l',1)*18,-18,12);yr=138+C(-d('handslot.l',2)*42,-18,15)
   h=C((b['hips'][2]-a['hips'][2])*35+4*w,0,8);lean=C(-d('chest',1)*34,-8,11)
   angle=C(d('handslot.l',1)*19,-14,14)
  out[k].append([round(v,6) for v in (t,x,y,angle,xr,yr,h,lean,w,i)])
(H/'keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
