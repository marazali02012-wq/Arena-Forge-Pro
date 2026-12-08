"""QA-only V6: separate, bounded planted-leg adjustment on exact V5."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]);a=src.read_bytes()
assert src.resolve()!=dst.resolve()
assert hashlib.sha256(a).hexdigest()=='a5c84b76a7389091bb14584868ce3236b049f6a9a2efb910a65b07adb5ec5cba'
old=b'    if(Math.abs(shift)>.02)for(let i=0;i<AF321.NB;i++)M[i*6+5]+=shift/k;'
extra=b'''
    // Leg-only correction after V5's shared shift. Smoothly extend into
    // adjacent swing boundaries, without pinning the middle of the swing.
    if(st.wW>.72&&st.wA<.10&&!env.stun&&st.hurt<.02&&k>0){
      const walkBlend=Math.min(1,(st.wW-.72)/.20);
      for(let i=0;i<2;i++){
        const phase=(st.p+i*.5)%1;
        let blend=phase<st.sf?1:Math.max(0,1-Math.min(phase-st.sf,1-phase)/.10);
        blend=blend*blend*(3-2*blend)*walkBlend;
        if(blend<=0)continue;
        const bone=AF321.BONES.SH[i];
        let sole=-Infinity,weight=0;
        for(const q of K._af317StoneWalk[i]){
          const y=afp286PosY(M,q);
          if(y>sole){sole=y;weight=0;for(let j=0;j<4;j++)if(q[2+j]===bone)weight+=q[6+j];}
        }
        if(!Number.isFinite(sole)||weight<.5)continue;
        const err=(sole-K.anchor[1])*k;
        const delta=-Math.sign(err)*Math.max(0,Math.abs(err)-.60)/weight;
        const correction=Math.max(-1.25,Math.min(1.25,delta))*blend;
        M[bone*6+5]+=correction/k;
      }
    }'''
assert a.count(old)==1
b=a.replace(old,old+extra,1)
assert b.count(old+extra)==1 and b.replace(old+extra,old,1)==a
dst.write_bytes(b);print(hashlib.sha256(b).hexdigest())
