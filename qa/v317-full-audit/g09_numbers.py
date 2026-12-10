#!/usr/bin/env python3
"""Build the Phase 28 damage-number clearance candidate."""
import argparse
from hashlib import sha256
from pathlib import Path

BASE = 'c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
OLD = b'&&afV320CaptionRects.every(r=>x+half+3<=r.l||x-half-3>=r.r||y+3<=r.t||y-size-3>=r.b);'
NEW = b'&&obstacles.every(r=>x+half+3<=r.l||x-half-3>=r.r||y+3<=r.t||y-size-3>=r.b);'
HOOK = b'function af310UpperDamageSlot(t,base,used,size){'
COLLECT = b'''function afG09NumberObstacles(){
  const blocks=afV320CaptionRects.concat(afV320HealthRects);
  for(const unit of units){
    const v=unit._vis;
    if(!v||unit.hp<=0||unit.isBarrier||!Number.isFinite(v.top)||!(v.px>0))continue;
    const st=unit._af321;
    let x=v.x,y=v.y-v.top+v.px*.16;
    if(st?.K&&st.V){
      const head=st.K.rig.hd;
      const local=AF321.apply(st.M,AF321.BONES.HEAD*6,head[0],head[1]);
      x=st.V[0]*local[0]+st.V[4];y=st.V[3]*local[1]+st.V[5];
    }
    blocks.push({l:x-v.px*.16,r:x+v.px*.16,t:y-v.px*.17,b:y+v.px*.17});
  }
  return blocks;
}
'''
DRAW = b'  const upperSlots=[];\n  for(const t of combatTexts){'
EDITS = (
    (HOOK, COLLECT + HOOK[:-2] + b',obstacles=afV320CaptionRects){'),
    (OLD, NEW),
    (DRAW, b'  const upperSlots=[],obstacles=combatTexts.length?afG09NumberObstacles():afV320CaptionRects;\n  for(const t of combatTexts){'),
    (b'af310UpperDamageSlot(t,base,upperSlots,Math.round(Math.max(11,Math.min(14,H*.019))*af328TextScale()));', b'af310UpperDamageSlot(t,base,upperSlots,Math.round(Math.max(11,Math.min(14,H*.019))*af328TextScale()),obstacles);'),
)


def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('expected the exact Phase 28 baseline')
    candidate = source
    for old, new in EDITS:
        if candidate.count(old) != 1:
            raise ValueError(f'non-unique anchor: {old!r}')
        candidate = candidate.replace(old, new, 1)
    restored = candidate
    for old, new in reversed(EDITS):
        restored = restored.replace(new, old, 1)
    if restored != source:
        raise ValueError('candidate cannot be reverted byte for byte')
    return candidate


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    candidate = build(args.source.read_bytes())
    with args.destination.open('xb') as output:
        output.write(candidate)
    print(sha256(candidate).hexdigest())
