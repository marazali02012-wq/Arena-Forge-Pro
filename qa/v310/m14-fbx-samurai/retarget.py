import json,sys,math
from pathlib import Path
p,o=map(Path,sys.argv[1:])
D=json.loads(p.read_text())
assert D['fps']==30 and D['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca'
C=lambda x,a,b:min(b,max(a,x))
spec={
 'normal':('Melee_Dualwield_Attack_Chop',[(-1,1,0,30,17),(-.8,4,.36,20,3),(-.62,7,.70,-4,-29),(-.42,10,.95,-27,-40),(-.23,14,1,-56,-47),(-.09,16,1,-56,-22),(0,22,1,17,8),(.14,24,1,38,24),(.33,26,1,47,33),(.53,29,.85,42,29),(.76,34,.55,33,21),(1,39,0,30,17)]),
 'guard':('Melee_Block',[(-1,1,0,30,17),(-.8,2,.35,10,1),(-.58,4,.67,-19,-14),(-.37,6,.9,-36,-27),(-.2,8,1,-45,-34),(0,11,1,-48,-36),(1,11,1,-48,-36)]),
 'counter':('Melee_Block_Attack',[(0,16,1,7,-5),(.11,17,1,26,15),(.25,19,1,44,29),(.41,21,.84,43,23),(.60,25,.62,39,18),(.78,28,.40,34,17),(1,33,0,30,17)])
}
def Ckey(q,kind):
 t,n,w,la,ra=q
 a=D['actions'][spec[kind][0]];v=a['values'][n-a['first']]
 L,R,hips,ch=[v[k] for k in ('handslot.l','handslot.r','hips','chest')]
 l=72+C((L[1]-ch[1]+(.37 if kind in ('counter','guard') else .10))*34,-18,28)
 rr=159+C((R[1]-ch[1]+.18)*46,-22,35)
 ly=161-C((L[2]-ch[2]+.20)*46,-8,29)
 ry=159-C((R[2]-ch[2]+.22)*54,-8,25)
 dy=C((.42-hips[2])*45,-4,5)
 tilt=C(-55*(ch[1]-hips[1]),-11,13)
 return [round(k,5) for k in (t,l,ly,la,rr,ry,dy,tilt,w,ra,n)]
out={k:[Ckey(q,k) for q in qs] for k,(_,qs) in spec.items()}
o.write_text(json.dumps(out,separators=(',',':'))+'\n')
