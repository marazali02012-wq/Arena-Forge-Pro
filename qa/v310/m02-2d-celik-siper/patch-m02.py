#!/usr/bin/env python3
"""M02 Steel Bulwark: presentation-only anchored turn and blade sweep."""
from pathlib import Path
import hashlib,sys
EXPECTED='42654d2c07fea27d22fb99314971d028c68aefa594c34e71960c2c3c9966ebcb'
p,q=map(Path,sys.argv[1:]); old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()==EXPECTED
s=old.decode(); edits=[]
def edit(a,b):
 global s
 assert s.count(a)==1, a
 s=s.replace(a,b,1);edits.append((a,b))
edit('function m01Grip(K,P,M,i,pose){', '''// Full rear rotation is not faked by mirroring a flat sprite. This is a planted 2D body pivot.
const m02TurnKeys=[
 // time from steel impact, chest roll, width, blade angle, arm, elbow, shield arm, crouch, lead foot
 [-.62,0,1, 26, 0,0,0,0,0],
 [-.48,-9,.89,-28,14,10,5,4,0],
 [-.30,-16,.73,-86,32,25,13,7,-3],
 [-.16,-13,.77,-109,34,29,14,8,-2],
 [-.05,-4,.91,-66,24,15,9,8,4],
 [0,9,.99,-10,14,5,15,11,9],
 [.071,12,.95,24,6,0,10,12,9],
 [.145,7,.98,32,0,0,5,8,6],
 [.32,0,1,26,0,0,0,0,0]
];
function m02Keys(t){
  for(let i=0;i<m02TurnKeys.length-1;i++)if(t>=m02TurnKeys[i][0]&&t<=m02TurnKeys[i+1][0]){
    const a=m02TurnKeys[i],b=m02TurnKeys[i+1],u=(t-a[0])/(b[0]-a[0]),w=u*u*(3-2*u);
    return a.map((v,n)=>lerp(v,b[n],w));
  }
  return null;
}
function m01Grip(K,P,M,i,pose){''')
edit('  mulRot(out,HEAD*6,out,CHEST*6,R.nk[0],R.nk[1],P.hd);','''  if(P.m02Turn){
    const o=CHEST*6,x=R.pv[0],cx=P.m02Turn[2];
    out[o+4]+=out[o]*(1-cx)*x;out[o+5]+=out[o+1]*(1-cx)*x;
    out[o]*=cx;out[o+1]*=cx;
  }
  mulRot(out,HEAD*6,out,CHEST*6,R.nk[0],R.nk[1],P.hd);''')
edit("const ax=P.m01Grip&&i===0?m01BladeAxis(R):K.itemAxis[i];","""let ax=P.m01Grip&&i===0?m01BladeAxis(R):K.itemAxis[i];
    if(P.m02Turn&&i===0){const raw=m01BladeAxis(R),n=Math.hypot(raw[0],raw[1])||1;ax=[raw[0]/n,raw[1]/n];}""")
edit('  P.wt[W_]=thr*Hs;','''  P.wt[W_]=thr*Hs;
  const m02=K.name==='af37_agir_zirhli'&&!env.dead&&!env.stun&&Number.isFinite(env.m02Ult)?m02Keys(env.m02Ult):null;
  P.m02Turn=m02;
  if(m02){
    const blend=sstep(-.62,-.48,env.m02Ult)*(1-sstep(.145,.32,env.m02Ult)),mx=m02[8]*f;
    P.rx=lerp(P.rx,0,blend); P.ry=lerp(P.ry,m02[7],blend);
    P.ch=lerp(P.ch,f*m02[1]*D2R,blend); P.hd=lerp(P.hd,-f*m02[1]*.43*D2R,blend);
    P.ua[0]=lerp(P.ua[0],-f*m02[4]*D2R,blend); P.fa[0]=lerp(P.fa[0],-f*m02[5]*D2R,blend);
    P.ua[1]=lerp(P.ua[1],f*m02[6]*D2R,blend); P.fa[1]=lerp(P.fa[1],-f*m02[6]*.55*D2R,blend);
    const bv=m01BladeAxis(R),cur=Number.isFinite(P.phi[0])?P.phi[0]:Math.atan2(bv[1],bv[0])/D2R;
    P.phi[0]=cur+wrap((m02[3]-cur)*D2R)/D2R*blend;
    P.ft[1][0]+=mx;P.ft[1][1]-=4*Math.sin(Math.PI*sstep(-.32,.015,env.m02Ult))*blend;
  }''')
edit("  if(u.heroType==='af37_kilicli_asker'&&u.hp>0&&!u._afBattleGhost&&!env.stun){",'''  if(u.heroType==='af37_agir_zirhli'&&P&&u._af285C&&u.hp>0&&!u._afBattleGhost&&!env.stun){
    const t=P.s===AF285_WIND?-.62+P.p*.48:elapsed-u._af285C.hitAt;
    if(Number.isFinite(t))env.m02Ult=t;
  }
  if(u.heroType==='af37_kilicli_asker'&&u.hp>0&&!u._afBattleGhost&&!env.stun){''')
check=s
for a,b in reversed(edits):
 assert check.count(b)==1
 check=check.replace(b,a,1)
assert check.encode()==old
q.write_bytes(s.encode())
print(hashlib.sha256(q.read_bytes()).hexdigest())
