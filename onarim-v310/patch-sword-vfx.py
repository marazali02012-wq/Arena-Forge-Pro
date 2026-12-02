#!/usr/bin/env python3
"""Visual-only sword skill effect, after the accepted Alize candidate."""
import argparse,hashlib
from pathlib import Path
BASE='002e531126df429802973a55219ca53ba7d12a1709b6edd9b8cd038f65668112'
ANCHOR='AF285_VFX.bone_wall=function(f,p){'
INSERT=r'''
  // Yan Yana: render the original two damage-synchronised events as sword cuts.
  // Every other card (including the skeleton) keeps its original renderer.
  if(f.card==='af37_kilicli_asker'){
    const at=af285At(f.lane,f.x0),px=at.px,dir=f.team==='ally'?1:-1;
    const q=Math.max(0,Math.min(1,p)),second=f.life>.29;
    const r=px*(.34+.14*q);
    ctx.save();try{
      ctx.translate(at.x,at.y-px*.54);
      ctx.scale(dir,second?-1:1);
      ctx.globalAlpha*=Math.max(0,1-q*q);
      ctx.lineCap='round';
      // One curved blade sweep with a dark rim and bright core, no new particle pool.
      const sweep=()=>{ctx.beginPath();ctx.moveTo(-r*.82,-r*.70);
        ctx.quadraticCurveTo(r*1.22,-r*.14,r*.35,r*.72);};
      ctx.strokeStyle='#71391b';ctx.lineWidth=Math.max(2.5,px*.105);sweep();ctx.stroke();
      ctx.strokeStyle='#ffb65b';ctx.lineWidth=Math.max(1.8,px*.065);sweep();ctx.stroke();
      ctx.strokeStyle='#fff4cc';ctx.lineWidth=Math.max(1,px*.025);sweep();ctx.stroke();
    }finally{ctx.restore();}
    return;
  }
'''
def patch(raw):
    if hashlib.sha256(raw).hexdigest()!=BASE:raise ValueError('expected accepted Alize v2 candidate')
    s=raw.decode('utf-8')
    if s.count(ANCHOR)!=1:raise ValueError('unexpected bone_wall renderer')
    out=s.replace(ANCHOR,ANCHOR+INSERT,1)
    assert out.replace(ANCHOR+INSERT,ANCHOR,1)==s
    return out.encode('utf-8')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    if a.source.resolve()==a.output.resolve():p.error('separate output required')
    a.output.write_bytes(patch(a.source.read_bytes()))
