"""M02 FBX shield retarget. M01 prereq is the verified isolated candidate."""
import sys,hashlib,json
from pathlib import Path
src,dst=map(Path,sys.argv[1:]);old=src.read_bytes();s=old.decode();edits=[]
assert hashlib.sha256(old).hexdigest()=='7720dfb78929ae6d4182e35bce3c0aef8bf07c04e4f180097e68de8697c65f6a'
data=json.dumps(json.loads(Path(__file__).with_name('m02-keys.json').read_text()),separators=(',',':'))
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);edits.append((b,a))
edit('if(R.quad||K.name==="af37_kilicli_asker")K.restArm=', 'if(R.quad||K.name==="af37_kilicli_asker"||K.name==="af37_agir_zirhli")K.restArm=')
edit('function solve(K,P,out){','''// M02 CC0 shield targets retain the stock 2D plate, sword and planted feet.
const M02_FBX_KEYS='''+data+''';
function m02Grip(K,P,M,i,pose){
  const R=K.rig,S=i?'R':'L',shield=R.shd.h===S,hand=R['h'+S];
  const rest=apply(M,FA[i]*6,hand[0],hand[1]),w=pose[8];
  const x=hand[0]+R.f*pose[shield?1:3],y=hand[1]+pose[shield?2:4];
  const ik=armIK(K,M,i,[lerp(rest[0],x,w),lerp(rest[1],y,w)]);
  mulRot(M,UA[i]*6,M,CHEST*6,R['s'+S][0],R['s'+S][1],ik[0]);
  mulRot(M,FA[i]*6,M,UA[i]*6,R['e'+S][0],R['e'+S][1],ik[1]);
}
function solve(K,P,out){''')
edit('    if(P.m01Grip)m01Grip(K,P,out,i,P.m01Grip);\n    let th=P.wp[i];','''    if(P.m01Grip)m01Grip(K,P,out,i,P.m01Grip);
    if(P.m02Guard)m02Grip(K,P,out,i,P.m02Guard);
    let th=P.wp[i];
    if(P.m02Guard&&R.shd.h===S){
      const q=P.m02Guard,w=q[8];
      th+=wrap(R.f*q[5]*D2R-Math.atan2(out[FA[i]*6+1],out[FA[i]*6]))*w;
    }''')
edit('  }else if(hurt>0){dx-=.035*hurt;lean-=8*hurt;head-=10*hurt;arm[0]-=7*hurt;arm[1]-=7*hurt;}','''  }else if(env.m02React&&!env.dead&&!env.stun){
    const q=m01Sample(M02_FBX_KEYS.react,env.m02React.t);
    if(q){lean+=q[1]*env.m02React.sign;head+=q[2]*env.m02React.sign;
      arm[0]+=q[3]*env.m02React.sign;arm[1]+=q[4]*env.m02React.sign;
      elb[0]+=q[3]*.86;elb[1]+=q[4]*.86;}
  }else if(hurt>0){dx-=.035*hurt;lean-=8*hurt;head-=10*hurt;arm[0]-=7*hurt;arm[1]-=7*hurt;}
  P.m02React=!!(env.m02React&&!m01React&&!env.dead&&!env.stun);''')
edit('  // ================= forward space -> sprite space =================','''  const q02=K.name==='af37_agir_zirhli'&&R.shd&&K.restArm&&!env.dead&&!env.stun&&Number.isFinite(env.m02Ult)
    ?m01Sample(M02_FBX_KEYS.guard,env.m02Ult):null;
  P.m02Guard=q02&&q02[8]>.001?q02:null;
  if(P.m02Guard){const w=q02[8];dx=lerp(dx,0,w);dy=lerp(dy,q02[6]/Hs,w);lean=lerp(lean,q02[7],w);
    head=lerp(head,-q02[7]*.35,w);thr=0;phiW=NaN;}
  // ================= forward space -> sprite space =================''')
edit('  const P=af285PoseOf(u),r=afM01HitVisual.get(u);','''  const P=af285PoseOf(u),r=afM01HitVisual.get(u);
  if(u.hp>0&&!u._afBattleGhost&&!env.stun){
    const b=afM02Reacts.get(u);
    if(b&&u.lane===b.lane&&elapsed>=b.t&&elapsed-b.t<=.43){
      env.m02React={t:(elapsed-b.t)/.43,sign:b.sign===(Math.sign(u.facingDir)||af285Dir(u))?1:-1};
    }
    if(u.heroType==='af37_agir_zirhli'){
      const c=u._af285C,h=afM02Slams.get(u);
      if(P&&c&&!c.done&&elapsed<c.hitAt){
        env.m02Ult=P.s===AF285_WIND?-.62+.48*P.p:Math.max(-.62,elapsed-c.hitAt);
      }else if(h&&u.lane===h.lane&&elapsed>=h.t&&elapsed-h.t<=.325){
        env.m02Ult=elapsed-h.t;
      }
    }
  }''')
edit('AF285_DEFS.af37_agir_zirhli={','''const afM02Slams=new WeakMap(),afM02Reacts=new WeakMap();
AF285_DEFS.af37_agir_zirhli={''')
edit("    for(const v of victims){af285Dmg(u,v,u.atk*.55,true,'#d9e6f2');af285Knock(u,v,.026);af285Delay(u,v,.35);}","""    afM02Slams.set(u,{t:elapsed,lane:u.lane});
    for(const v of victims){
      const d=af285Dmg(u,v,u.atk*.55,true,'#d9e6f2');
      if(d>0&&v.hp>0&&!v.isBarrier&&!v._afBattleGhost)
        afM02Reacts.set(v,{t:elapsed,lane:v.lane,sign:Math.sign(u.x-v.x)||-dir});
      af285Knock(u,v,.026);af285Delay(u,v,.35);
    }""")
check=s
for new,prev in reversed(edits):
 assert check.count(new)==1
 check=check.replace(new,prev,1)
assert check.encode()==old
dst.write_bytes(s.encode())
print(hashlib.sha256(dst.read_bytes()).hexdigest())
