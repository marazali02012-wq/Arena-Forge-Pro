from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
a=b"""  ctx.globalAlpha*=u.hp>0?.43:.30; // V319: shield remains visible without hiding the fighter
"""
b=b"""  let alpha=u.hp>0?.43:.30;
  // Altin Nobet's gold domes are individually transparent, but stacked sprites
  // can hide fighters. Share the original opacity budget only where domes meet.
  if((u._af285DomeC|0)===1){
    let overlap=1;
    const l=pos.x-Wf/2,r=pos.x+Wf/2,topY=pos.y+2-Hf*M.ground,botY=topY+Hf;
    for(const v of units){
      if(v===u||(v._af285DomeC|0)!==1||!(v._af285Dome>0)||v._af285DomeB>0&&elapsed-v._af285DomeB>=.42)continue;
      const p=af285Pos(v),vh=Math.min(Math.max(p.top||0,p.px*.8)*1.24,Math.max(1,(p.y-Math.max(2,H*.145))/(M.ground-M.domeTop)));
      const vx=vh*.66,vy=p.y+2-vh*M.ground;
      if(p.x+vx>l&&p.x-vx<r&&vy+vh>topY&&vy<botY)overlap++;
    }
    if(overlap>1)alpha=Math.min(alpha,1-Math.pow(.57,1/overlap));
  }
  ctx.globalAlpha*=alpha;
"""
assert src.count(a)==1
out=src.replace(a,b)
Path(sys.argv[2]).write_bytes(out)
print(hashlib.sha256(out).hexdigest())
