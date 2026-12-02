#!/usr/bin/env python3
"""Visual-only sword skill effect, after the accepted Alize candidate."""
import argparse,hashlib
from pathlib import Path
BASE='002e531126df429802973a55219ca53ba7d12a1709b6edd9b8cd038f65668112'
ANCHOR='/* ===== v2.98 SPRITE YETENEK EFEKTLERİ ====='
WRAP_START='\n{\n  const priorBoneWall=AF285_VFX.bone_wall;\n  AF285_VFX.bone_wall=function(f,p){'
WRAP_END='\n    return priorBoneWall.call(this,f,p);\n  };\n}\n'
INSERT=r'''
  // Yan Yana: render the original two damage-synchronised events as sword cuts.
  // Every other card (including the skeleton) keeps its original renderer.
  if(f.card==='af37_kilicli_asker'){
    const at=af285At(f.lane,f.x0),px=at.px,dir=f.team==='ally'?1:-1;
    const q=Math.max(0,Math.min(1,p)),second=f.life>.29;
    const r=px*(.48+.12*q);
    ctx.save();try{
      ctx.translate(at.x-dir*px*.36,at.y-px*.48);
      ctx.scale(dir,second?-1:1);
      ctx.globalAlpha*=Math.max(0,1-q*q);
      ctx.lineCap='round';
      // One curved blade sweep with a dark rim and bright core, no new particle pool.
      const sweep=()=>{ctx.beginPath();ctx.moveTo(-r*.82,-r*.70);
        ctx.quadraticCurveTo(r*1.22,-r*.14,r*.35,r*.72);};
      ctx.strokeStyle='#613019';ctx.lineWidth=Math.max(3,px*.15);sweep();ctx.stroke();
      ctx.strokeStyle='#ffb23b';ctx.lineWidth=Math.max(2,px*.095);sweep();ctx.stroke();
      ctx.strokeStyle='#fff4cc';ctx.lineWidth=Math.max(1.2,px*.038);sweep();ctx.stroke();
    }finally{ctx.restore();}
    return;
  }
'''
def patch(raw):
    if hashlib.sha256(raw).hexdigest()!=BASE:raise ValueError('expected accepted Alize v2 candidate')
    s=raw.decode('utf-8')
    if s.count(ANCHOR)!=1:raise ValueError('unexpected bone_wall renderer')
    wrapper=WRAP_START+INSERT+WRAP_END
    assert s.index('window.__AFP297RemovedFx=')<s.index(ANCHOR)
    out=s.replace(ANCHOR,wrapper+ANCHOR,1)
    # Offset only the sword's skill caption, away from the target's damage stack.
    old='  const x=Math.max(half,Math.min(W-half,pos.x));'
    new="  const labelX=f.card==='af37_kilicli_asker'?pos.x-(f.team==='ally'?1:-1)*Math.max(half+12,pos.px*.95):pos.x;\n  const x=Math.max(half,Math.min(W-half,labelX));"
    a=out.index('AF285_VFX.label=function(f,p){');b=out.index('\n};',a)
    label=out[a:b]
    if label.count(old)!=1:raise ValueError('unexpected label renderer')
    out=out[:a]+label.replace(old,new,1)+out[b:]
    assert out.replace(wrapper+ANCHOR,ANCHOR,1).replace(new,old,1)==s
    return out.encode('utf-8')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    if a.source.resolve()==a.output.resolve():p.error('separate output required')
    a.output.write_bytes(patch(a.source.read_bytes()))
