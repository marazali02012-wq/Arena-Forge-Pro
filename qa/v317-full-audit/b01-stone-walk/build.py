#!/usr/bin/env python3
"""Keep the original Stone Giant art; replace its idle foot slide with two settling steps."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
before=src.read_bytes()
assert hashlib.sha256(before).hexdigest()=='938fec186702fbb6221ee94ce59c853389b1009db6cb407784ecad57b1612b25'
a=b'  // combat stance while engaged and not stepping\n'
b=b'''  // Stone Giant: settle each foot through a short lift, not across the ground.
  // The rig, unit speed and attack timeline remain unchanged.
  if(K.name==='af37_tas_devi'){
    if(env.dead||env.stun){st.afpStoneSettle=null;st.afpStoneFeet=null;}
    else if(moving){
      st.afpStoneSettle=null;
      st.afpStoneFeet=feet.map(v=>v.slice());
    }else{
      if(st.afpStoneFeet){
        const from=st.afpStoneFeet;st.afpStoneFeet=null;
        const ground=[0,1].map(i=>(K.footSole?K.footSole.g-K.footSole.o[i]:K.groundY)-R[i?'fR':'fL'][1]);
        const first=(from[0][1]-ground[0])<=(from[1][1]-ground[1])?0:1;
        st.afpStoneSettle={from,first,at:env.t};
      }
      const k=st.afpStoneSettle;
      if(k&&env.t-k.at>=.28){for(const foot of feet){foot[0]=0;foot[1]=0;}}
      else if(k){
        for(let i=0;i<2;i++){
          const p=clamp((env.t-k.at-(i===k.first?0:.14))/.14,0,1);
          const turn=sstep(.12,.88,p);
          feet[i][0]=lerp(k.from[i][0],0,turn);
          feet[i][1]=lerp(k.from[i][1],0,turn)-Hs*.040*Math.sin(Math.PI*p);
        }
      }
    }
  }
  // combat stance while engaged and not stepping
'''
assert before.count(a)==1
after=before.replace(a,b,1)
assert after.count(b)==1 and after.replace(b,a,1)==before
with dst.open('xb') as f:f.write(after)
print(hashlib.sha256(after).hexdigest())
