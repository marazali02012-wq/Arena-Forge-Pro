"""Build M01 depth-step guard from exact Phase 28. No combat/game authority changes."""
from hashlib import sha256
from pathlib import Path
import argparse
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
EDITS=[
(b'function pose(K,st,env){',b'''// M01 presentation guard: absorb only sudden vertical depth changes while a shoe
// remains in the same world-space lock. The original gait and toe-off gate own X.
function afM01DepthStep(K,st,env,feet,moving){
  const {Y,k,sx,px}=env.m01Contact, dt=env.dt;
  if(st.tau!==null||st.wW<=.98||(!moving&&dt>0)||dt>.07){
    st.m01Depth=null;return;
  }
  const prev=st.m01Depth;
  const history=prev&&prev.sx===sx&&prev.k===k?prev:{sx,k,last:[null,null]};
  st.m01Depth=history;
  for(let i=0;i<2;i++){
    const q=(st.p+i*.5)%1, old=history.last[i], f=feet[i], rest=K.rig[i?'fR':'fL'];
    const raw=Y+(rest[1]+f[1]-K.anchor[1])*k;
    let y=raw, active=false;
    if(old&&q+.25>=old.q){
      const delta=raw-old.y, stance=q<st.sf;
      const locked=old.q<st.sf&&st.m01Plant?.feet[i]!=null;
      if(old.active||(locked&&stance&&Math.abs(delta)>.034*px)){
        const max=dt*px*(stance?.45:.85);
        // Bound extension before the leg IK solver; large external jumps stay stock.
        if(Math.abs(delta)<=.135*px){
          y=old.y+clamp(delta,-max,max);
          active=Math.abs(raw-y)>.0001;
        }
      }
    }
    history.last[i]={q,y,active};
    f[1]+=(y-raw)/k;
  }
}
function pose(K,st,env){'''),
(b'    afM01Plant(K,st,env,feet);',b'''    afM01Plant(K,st,env,feet);
    afM01DepthStep(K,st,env,feet,moving);'''),
(b'  }else if(st.m01Plant){st.m01Plant=null;}',b'  }else if(st.m01Plant||st.m01Depth){st.m01Plant=null;st.m01Depth=null;}'),
(b'env.m01Contact={X:x,Y:y,sx:fsVis*rig.f*k,k,squadBack:',b'env.m01Contact={X:x,Y:y,sx:fsVis*rig.f*k,k,px,squadBack:'),
]
def build(data):
    assert sha256(data).hexdigest()==BASE
    output=data
    for before,after in EDITS:
        assert output.count(before)==1
        output=output.replace(before,after,1)
    reverse=output
    for before,after in EDITS[::-1]:
        assert reverse.count(after)==1
        reverse=reverse.replace(after,before,1)
    assert reverse==data
    return output
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('base',type=Path);cli.add_argument('candidate',type=Path);p=cli.parse_args()
    d=build(p.base.read_bytes())
    with p.candidate.open('xb') as out:out.write(d)
    print(sha256(d).hexdigest())
