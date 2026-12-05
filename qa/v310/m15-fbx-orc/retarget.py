"""Sample the genuine FBX tracks into side-on 2D targets; no root motion is exported."""
import json
from pathlib import Path
H=Path(__file__).parent
U=json.loads((H/'ual-samples.json').read_text())
K=json.loads((H/'kay-samples.json').read_text())
assert U['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
assert K['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca'
assert U['fps']==K['fps']==30
C=lambda a,x,y:max(x,min(a,y))
def row(t,f,w,ang,kind):
    special=kind=='charge'
    src=U['actions']['Shield_Dash']['frames'] if special else K['actions']['Melee_2H_Attack_Chop']['values']
    root,sp,l,r=(('pelvis','spine_03','hand_l','hand_r') if special else ('hips','chest','handslot.l','handslot.r'))
    a,b=src[f-1],src[0]
    delta=lambda n,axis:(a[n][axis]-a[root][axis])-(b[n][axis]-b[root][axis])
    if special:
        # Pull the shield-holding arm into the shoulder; preserve the off-hand axe.
        xL=57+C(31*delta(l,1),-12,25); yL=155+C(-25*delta(l,2),-12,14)
        xR=190+C(19*delta(r,1),-20,13); yR=153+C(-33*delta(r,2),-20,17)
        crouch=C((.85-a[root][2])*32,0,12)
        lean=C((a[sp][1]-a[root][1])*92,1,19)
    else:
        xL=57+C(-27*delta(l,1),-15,22); yL=155+C(-27*delta(l,2),-16,11)
        xR=190+C(-33*delta(r,1),-23,24); yR=153+C(-76*delta(r,2),-25,8)
        crouch=C((.96-a[sp][2])*36,-2,4)
        lean=C(-(a[sp][1]-a[root][1])*39,-9,13)
    return [round(x,5) for x in [t,xL,yL,ang,xR,yR,crouch,lean,w,f]]
spec={
 'charge':[(-1,17,0,-8),(-.83,15,.45,-13),(-.66,12,.78,-18),(-.50,8,1,-22),(-.33,6,1,-28),(-.16,4,1,-31),(0,5,1,-29),(.16,7,1,-27),(.34,13,.9,-19),(.55,17,.65,-14),(.76,22,.38,-9),(1,34,0,-8)],
 'chop':[(-1,1,0,-8),(-.8,5,.36,-19),(-.62,9,.72,-43),(-.41,14,.92,-72),(-.20,18,1,-102),(-.08,22,1,-59),(0,26,1,-11),(.14,27,1,21),(.34,29,.91,36),(.55,34,.67,21),(.78,42,.34,3),(1,50,0,-8)]
}
(H/'keys.json').write_text(json.dumps({n:[row(*item,n) for item in rows] for n,rows in spec.items()},separators=(',',':'))+'\n')
