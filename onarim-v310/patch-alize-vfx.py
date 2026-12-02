#!/usr/bin/env python3
"""Visual-only Alize Rüzgâr Kesiği atlas on the exact original v309 source."""
import argparse, base64, hashlib
from pathlib import Path
BASE='44660d8b0817349fa932c7ee7b77ffd0e8cecd41eedf1eafd1ab170b86817908'
ASSET='dfd9bf3ab6230c4c401b39264393a041a1a9a5d13c32ed768429acdbff54b7b6'
HELPER=r'''/* AF310_ALIZE_VISUAL_ONLY */
let af310AlizeImage=null;
function af310AlizeAtlas(){
  if(!af310AlizeImage){af310AlizeImage=new Image();af310AlizeImage.decoding='async';af310AlizeImage.src='data:image/webp;base64,__ATLAS__';}
  return af310AlizeImage.complete&&af310AlizeImage.naturalWidth===256&&af310AlizeImage.naturalHeight===192?af310AlizeImage:null;
}
function af310AlizeFrame(im,frame,x,y,w,h,alpha,flip){
  if(!im||!Number.isFinite(x)||!Number.isFinite(y)||!(w>0&&h>0))return false;
  frame=Math.max(0,Math.min(11,frame|0));
  ctx.save();try{
    ctx.globalAlpha*=Math.max(0,Math.min(1,alpha));ctx.translate(x,y);
    if(flip)ctx.scale(-1,1);
    ctx.drawImage(im,(frame%4)*64,Math.floor(frame/4)*64,64,64,-w*.5,-h*.88,w,h);
  }finally{ctx.restore();}
  return true;
}
function af310AlizeCue(u,P){
  if(u.heroType!=='afn_alize_bicakli'||!P||u.hp<=0||u._afBattleGhost)return;
  if(P.s!==AF285_WIND&&P.s!==AF285_CAST)return;
  const im=af310AlizeAtlas();if(!im)return;
  const p=Math.max(0,Math.min(.999999,P.p)),at=af285Pos(u),size=at.px*1.38;
  const frame=(P.s===AF285_WIND?0:4)+Math.floor(p*4);
  af310AlizeFrame(im,frame,at.x,at.y+2,size,size,.95,u.team==='enemy');
}
function af310AlizeTrail(a,b,px,q){
  // Tapered wind ribbon with a dark teal silhouette and bright narrow core.
  // Two fills only; no blur, particles, or extra textures.
  const lift=px*.42, ax=a.x,ay=a.y-lift,bx=b.x,by=b.y-lift;
  const mx=(ax+bx)/2,my=(ay+by)/2;
  ctx.save();try{
    ctx.globalAlpha*=1-q*.78;
    function ribbon(up,down,color){
      ctx.beginPath();ctx.moveTo(ax,ay);
      ctx.quadraticCurveTo(mx,my-up,bx,by);
      ctx.quadraticCurveTo(mx,my+down,ax,ay);
      ctx.closePath();ctx.fillStyle=color;ctx.fill();
    }
    ribbon(px*.22,px*.075,'#075064');
    ribbon(px*.12,px*.015,'#c9fff9');
  }finally{ctx.restore();}
}
function af310AlizeDash(f,p){
  if(f.card!=='afn_alize_bicakli'||!Number.isFinite(f.x1))return false;
  const im=af310AlizeAtlas();if(!im)return false;
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),px=b.px;
  const flip=b.x<a.x||(b.x===a.x&&f.team==='enemy');
  // The original impact already relocated the unit. Only the trail spans the real path.
  if(p<.55){const q=p/.55;
    af310AlizeTrail(a,b,px,q);
    af310AlizeFrame(im,4+Math.min(3,Math.floor(q*4)),(a.x+b.x)/2,(a.y+b.y)/2,Math.min(px*3.2,Math.abs(b.x-a.x)+px*.85),px*1.12,1-q*.48,flip);}
  // Impact is not delayed by the visual. Strike is visible immediately and then fades.
  af310AlizeFrame(im,8+Math.min(3,Math.floor(p*4)),b.x,b.y+2,px*1.58,px*1.58,Math.min(1,(1-p)*2.4),flip);
  return true;
}
'''

def once(s,old,new):
    if s.count(old)!=1:raise ValueError('unexpected anchor '+old[:100])
    return s.replace(old,new,1)

def patch(raw,atlas):
    if hashlib.sha256(raw).hexdigest()!=BASE:raise ValueError('wrong original v309')
    if hashlib.sha256(atlas).hexdigest()!=ASSET:raise ValueError('wrong atlas')
    s=raw.decode('utf-8')
    s=once(s,'function af285Draw(){',HELPER.replace('__ATLAS__',base64.b64encode(atlas).decode('ascii'))+'function af285Draw(){')
    a='const P=af285Busy(u)?af285PoseOf(u):null;if(!P||!def.vis)continue;'
    s=once(s,a,"const P=af285Busy(u)?af285PoseOf(u):null;\n    if(P&&u.heroType==='afn_alize_bicakli'){try{af310AlizeCue(u,P);}catch(_){}}\n    if(!P||!def.vis)continue;")
    a='AF285_VFX.shadow_dash=function(f,p){'
    s=once(s,a,a+'\n  if(f.card===\'afn_alize_bicakli\'&&af310AlizeDash(f,p))return;')
    return s.encode('utf-8')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('atlas',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    if a.source.resolve()==a.output.resolve():p.error('separate output required')
    a.output.write_bytes(patch(a.source.read_bytes(),a.atlas.read_bytes()))
