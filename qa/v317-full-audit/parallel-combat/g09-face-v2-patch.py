#!/usr/bin/env python3
import argparse, hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);p.add_argument('--sha',required=True)
a=p.parse_args();b=a.input.read_bytes();assert hashlib.sha256(b).hexdigest()==a.sha
s=b.decode();start=s.index('function drawCombatTexts(dt){');end=s.index('function af311UsesGrave(u)',start)
old=s[start:end]
new=r'''function af310FaceProtection(){
  // Current original animated head anchor only; guessing atlas/legacy geometry would displace valid numbers.
  const heads=[];
  for(const u of units){
    if(!af316DepthOrdinary(u)||window.AFNewMinions.has(u.heroType)||!u._vis)continue;
    const s=u._af321,K=s?.K,M=s?.M,V=s?.V;if(!K||!M||!V)continue;
    const h=K.rig.head||[K.anchor[0],K.anchor[1]-K.Hs*.78];
    const [x,y]=AF321.bonePoint(K,M,AF321.BONES.HEAD,h[0],h[1],V);
    const r=Math.max(4,Math.min(8,u._vis.px*.11));
    if(Number.isFinite(x)&&Number.isFinite(y)&&Math.abs(x-u._vis.x)<=u._vis.px*.48)heads.push({x,y,r});
  }
  return heads;
}
const af310FaceSide=new WeakMap();
function af310KeepNumberFaces(rows,em,dt){
  if(af321Mode!=='2d'||!playing||!rows.length)return;
  const heads=af310FaceProtection(),limit=28,step=Math.max(1,Math.min(7,Math.max(0,dt)*200));
  for(const r of rows){
    const {t,y,half}=r;
    if(!/^-[1-9]\d{0,5}(?:\.\d{1,3})?$/.test(t.text))continue;
    const near=heads.filter(q=>Math.abs(q.x-r.x)<=limit+half+q.r&&q.y+q.r>=y-em-3&&q.y-q.r<=y+3);
    const clear=x=>near.every(q=>x+half<q.x-q.r||x-half>q.x+q.r);
    const free=x=>x-half>=2&&x+half<=W-2&&rows.every(q=>q===r||Math.abs(q.x-x)>=q.half+half+3||Math.abs(q.y-y)>=em+5)
      &&afV320CaptionRects.every(q=>x+half+3<=q.l||x-half-3>=q.r||y+3<=q.t||y-em-3>=q.b);
    const prefer=r.x>W*.5?-1:1;
    let last=af310FaceSide.get(t),target=0;
    if(last&&((last.w!==W)||(last.h!==H)))last=null;
    if(last&&last.dx&&free(r.x+last.dx)){r.x+=last.dx;continue;}
    const ds=last?.side?[last.side]:[prefer,-prefer];
    if(!clear(r.x)||last?.dx){
      outer:for(const dx of [8,12,16,20,24,28])for(const side of ds){
        const d=dx*side;
        if(clear(r.x+d)&&free(r.x+d)){target=d;break outer;}
      }
    }
    let dx=target;
    if(last){
      const wanted=last.dx+Math.max(-step,Math.min(step,target-last.dx));
      const other=last.dx+Math.max(-step,Math.min(step,-last.dx));
      dx=[wanted,other,last.dx,0].find(d=>free(r.x+d))??0;
    }
    af310FaceSide.set(t,{w:W,h:H,dx,side:last?.side||Math.sign(target)||Math.sign(dx)});
    r.x+=dx;
  }
}
function drawCombatTexts(dt){try{af263DrawBossDeaths();}catch(_){} /* v3.60.263 AN */
  const upperSlots=[],placements=[],em=Math.round(Math.max(11,Math.min(14,H*.019))*af328TextScale());
  ctx.save();ctx.font=`1000 ${em}px system-ui`;
  for(const t of combatTexts){
    t.life-=dt;t.y-=27*dt;const alpha=Math.max(0,t.life/t.max);
    const base=af310NumberDisplay(t),display=af310UpperDamageSlot(t,base,upperSlots,em);
    if(!display||alpha<=0)continue;
    placements.push({t,alpha,x:display.x,y:display.y,half:upperSlots[upperSlots.length-1].half});
  }
  af310KeepNumberFaces(placements,em,dt);
  for(const {t,x,y,alpha} of placements){
    ctx.save();ctx.globalAlpha=alpha;ctx.textAlign='center';ctx.lineJoin='round';ctx.lineWidth=4;
    ctx.strokeStyle='rgba(10,8,15,.95)';ctx.shadowColor='#000';ctx.shadowBlur=LOW_POWER_DEVICE?0:3;ctx.strokeText(t.text,x,y);
    ctx.shadowColor=t.color;ctx.shadowBlur=LOW_POWER_DEVICE?0:7;ctx.fillStyle=t.color;ctx.fillText(t.text,x,y);ctx.restore();
  }
  ctx.restore();
  combatTexts=combatTexts.filter(t=>t.life>0);
}
'''
assert s.count(old)==1
out=s.replace(old,new);assert out.replace(new,old)==s
a.output.write_bytes(out.encode());print(hashlib.sha256(out.encode()).hexdigest())
