from pathlib import Path
import json,math
H=Path(__file__).parent
U=json.loads((H/'ual-samples.json').read_text())
K=json.loads((H/'kay-samples.json').read_text())
assert U['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d' and U['fps']==30
assert K['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca' and K['fps']==30
C=lambda x,l,h:max(l,min(h,x))
rows={
 'normal':[(-1,1,0,24),(-.82,4,.42,25),(-.66,7,.75,22),(-.49,9,.95,18),(-.26,11,1,12),(-.10,13,1,7),(0,16,1,3),(.16,19,.98,4),(.34,23,.80,8),(.55,30,.58,14),(.76,38,.30,20),(1,49,0,24)],
 'gift':[(-1,3,0,24),(-.81,6,.40,37),(-.66,9,.68,46),(-.50,12,.89,44),(-.32,16,1,32),(-.18,18,1,24),(-.07,20,1,24),(0,22,1,17),(.16,24,.94,19),(.37,28,.78,28),(.59,32,.56,30),(.79,37,.29,26),(1,41,0,24)]
}
out={}
for k,basis in rows.items():
 out[k]=[]
 for t,i,w,angle in basis:
  if k=='gift':
   seq=U['actions']['OverhandThrow']['frames'];a,b=seq[i-1],seq[2]
   def d(n,x):return(a[n][x]-a['pelvis'][x])-(b[n][x]-b['pelvis'][x])
   lx=100+C(d('hand_l',1)*18,-11,8);ly=175+C(-d('hand_l',2)*20,-9,12)
   rx=178+C(d('hand_r',1)*28,-14,24);ry=150+C(-d('hand_r',2)*40,-40,14)
   h=C((b['pelvis'][2]-a['pelvis'][2])*29,0,7);lean=C(d('spine_03',1)*36,-6,10)
  else:
   seq=K['actions']['Melee_1H_Attack_Stab']['values'];a,b=seq[i-1],seq[0]
   def d(n,x):return(a[n][x]-a['hips'][x])-(b[n][x]-b['hips'][x])
   lx=100+C(-d('handslot.r',1)*42,-20,30);ly=175+C(-d('handslot.r',2)*39,-20,11)
   rx=178+C(-d('handslot.l',1)*14,-12,12);ry=150+C(-d('handslot.l',2)*17,-8,11)
   h=C((b['hips'][2]-a['hips'][2])*31,0,7);lean=C(-d('chest',1)*45,-7,13)
  out[k].append([round(v,6) for v in (t,lx,ly,angle,rx,ry,h,lean,w,i)])
(H/'keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
