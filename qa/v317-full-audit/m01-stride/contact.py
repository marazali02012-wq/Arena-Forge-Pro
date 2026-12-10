#!/usr/bin/env python3
"""Build the isolated Phase 28 M01 contact and slash candidate."""
import argparse
from hashlib import sha256
from pathlib import Path

BASE = '933c503121fca1a266200c14ed9b232448230d1c0f5e9f530eb064ba2951d3fc'

EDITS = (
    (b'function pose(K,st,env){', b'''// M01 uses the existing wrist pivot, with a compact step and extended striking arm.
const afM01SlashKeys=[
 [-1,0,0,0,0,0,0,null,0,0,0],[-.55,-.025,0,-6,-3,36,47,-113,-8,6,0],
 [-.18,-.03,0,-8,-3,51,38,-144,-10,6,0],[0,.018,.018,6,1,48,-5,24,8,7,0],
 [.22,.020,.022,8,2,36,-8,65,10,6,0],[1,0,0,0,0,0,0,null,0,0,0]];
function afM01Plant(K,st,env,feet){
  const {sx,k,X,Y}=env.m01Contact;
  const previous=st.m01Plant;
  const fresh=!previous||previous.sx!==sx||previous.k!==k||Math.abs(X-previous.X)>K.Hs*k*.35;
  const plant=fresh?{sx,k,X,feet:[null,null]}:previous;
  plant.X=X;st.m01Plant=plant;
  for(let i=0;i<2;i++){
    const q=(st.p+i*.5)%1, foot=feet[i], rest=K.rig[i?'fR':'fL'];
    if(q>=st.sf&&st.wW>.48){plant.feet[i]=null;continue;}
    const x=X+(rest[0]+K.rig.f*foot[0]-K.anchor[0])*sx;
    const y=Y+(K.footSole.g-K.footSole.o[i]-K.anchor[1])*k;
    const held=plant.feet[i]??(plant.feet[i]=[x,y,q]);
    if(q+.25<held[2]){plant.feet[i]=[x,y,q];continue;}
    held[2]=q;
    const release=st.wW>.48?1-sstep(st.sf-.11,st.sf,q):sstep(.08,.48,st.wW);
    const max=K.Hs*.09;
    foot[0]+=K.rig.f*clamp((held[0]-x)/sx,-max,max)*release;
    foot[1]=lerp(foot[1],(held[1]-Y)/k+K.anchor[1]-rest[1],release);
  }
}
function pose(K,st,env){'''),
    (b'    const [a,b,u]=interpKeys(S.keys,tau);', b"    const [a,b,u]=interpKeys(env.m01Contact&&R.atk==='slash'?afM01SlashKeys:S.keys,tau);"),
    (b'    dx+=L*.85;', b'    dx+=L*(env.m01Contact?.28:.85);'),
    (b'    st.lungeFoot=fi;st.lungeX=L*.9;st.lungeLift=(ev>0&&ev<1)?lift:0;', b'''    st.lungeFoot=fi;st.lungeX=L*(env.m01Contact?.38:.9);
    st.lungeLift=(ev>0&&ev<1)?lift*(env.m01Contact?.38:1):0;'''),
    (b'  // pelvis drop: lower the hips', b'''  if(env.m01Contact){
    afM01Plant(K,st,env,feet);
    dx-=env.m01Contact.squadBack;
    for(let i=0;i<2;i++){
      const rest=R[i?'fR':'fL'];
      P.ft[i][0]=rest[0]+f*feet[i][0];
      P.ft[i][1]=rest[1]+feet[i][1];
    }
    if(st.lungeX&&st.wW<.48){const i=st.lungeFoot;P.ft[i][0]+=f*st.lungeX*Hs;P.ft[i][1]-=st.lungeLift*Hs;}
  }else if(st.m01Plant){st.m01Plant=null;}
  // pelvis drop: lower the hips'''),
    (b'  af285PoseEnv(u,env);const M=AF321.pose(poseK,st,env);', b'''  if(K.name==='af37_kilicli_asker'&&!env.stun&&!u._afBattleGhost&&!u._afCrowdPassActive&&!af285PoseOf(u)){
    afp286FootSole(K);
    const dir=u.team==='ally'?1:-1;
    const peer=u._af290Group&&u._afSkeletonCloneSide>0&&units.find(v=>v!==u&&v.hp>0&&
      v.heroType===u.heroType&&v.lane===u.lane&&v.team===u.team&&v._af290Group===u._af290Group);
    const gap=peer?(laneX(peer.x)-laneX(u.x))*dir:Infinity;
    const spacing=peer?Math.max(0,Math.min(.24,(.42-gap/px)*.65)):0;
    const smooth=dt>0?1-Math.exp(-dt*16):0;
    st.m01SquadBack=(st.m01SquadBack||0)+(spacing-(st.m01SquadBack||0))*smooth;
    env.m01Contact={X:x,Y:y,sx:fsVis*rig.f*k,k,squadBack:st.m01SquadBack*dir*fsVis};
  }
  af285PoseEnv(u,env);const M=AF321.pose(poseK,st,env);'''),
)


def build(data):
    if sha256(data).hexdigest() != BASE:
        raise ValueError('expected the exact Phase 28 stride candidate')
    candidate = data
    for old, new in EDITS:
        if candidate.count(old) != 1:
            raise ValueError(f'non-unique anchor {old!r}')
        candidate = candidate.replace(old, new, 1)
    restored = candidate
    for old, new in reversed(EDITS):
        restored = restored.replace(new, old, 1)
    if restored != data:
        raise ValueError('candidate cannot be reverted byte for byte')
    return candidate


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('candidate', type=Path)
    args = parser.parse_args()
    candidate = build(args.source.read_bytes())
    with args.candidate.open('xb') as out:
        out.write(candidate)
    print(sha256(candidate).hexdigest())
