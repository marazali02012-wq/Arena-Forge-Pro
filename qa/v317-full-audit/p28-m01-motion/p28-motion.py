"""Visual-only M01 stance release. Exact private Phase 28 input required."""
from hashlib import sha256
from pathlib import Path
import argparse
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
OLD=b'''    if(q>=st.sf&&st.wW>.48){plant.feet[i]=null;continue;}
    const x=X+(rest[0]+K.rig.f*foot[0]-K.anchor[0])*sx;
    const y=Y+(K.footSole.g-K.footSole.o[i]-K.anchor[1])*k;
    const held=plant.feet[i]??(plant.feet[i]=[x,y,q]);
    if(q+.25<held[2]){plant.feet[i]=[x,y,q];continue;}
    held[2]=q;
    const release=st.wW>.48?1-sstep(st.sf-.11,st.sf,q):sstep(.08,.48,st.wW);
    const max=K.Hs*.09;
    foot[0]+=K.rig.f*clamp((held[0]-x)/sx,-max,max)*release;
    foot[1]=lerp(foot[1],(held[1]-Y)/k+K.anchor[1]-rest[1],release);'''
NEW=b'''    const swing=q>=st.sf&&st.wW>.48;
    const fade=swing?1-sstep(st.sf,st.sf+.18,q):1;
    if(fade<=0||swing&&!plant.feet[i]){plant.feet[i]=null;continue;}
    const x=X+(rest[0]+K.rig.f*foot[0]-K.anchor[0])*sx;
    const sole=K.footSole.g-K.footSole.o[i],y=Y+(sole-K.anchor[1])*k;
    const held=plant.feet[i]??(plant.feet[i]=[x,y,q]);
    if(q+.25<held[2]){plant.feet[i]=[x,y,q];continue;}
    held[2]=q;
    const release=st.wW>.48?(swing?1-sstep(st.sf,st.sf+.11,q):1):sstep(.08,.48,st.wW);
    const max=K.Hs*.09;
    foot[0]+=K.rig.f*clamp((held[0]-x)/sx,-max,max)*release;
    if(swing){
      // Release from world-space contact after toe-off, preserving the existing swing lift.
      const verticalCap=K.Hs*.21;
      const groundCorrection=clamp((held[1]-y)/k,-verticalCap,verticalCap);
      foot[1]+=groundCorrection*fade;
    }else{
      foot[1]=lerp(foot[1],(held[1]-Y)/k+K.anchor[1]-rest[1],release);
    }'''
def build(data):
    assert sha256(data).hexdigest()==BASE and data.count(OLD)==1
    changed=data.replace(OLD,NEW,1)
    assert changed.count(NEW)==1 and changed.replace(NEW,OLD,1)==data
    return changed
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base',type=Path);parser.add_argument('candidate',type=Path)
    p=parser.parse_args();data=build(p.base.read_bytes())
    with p.candidate.open('xb') as f:f.write(data)
    print(sha256(data).hexdigest())
