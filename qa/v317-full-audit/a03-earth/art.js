const afA03ArtData = __A03_ART_DATA__;
let afA03ArtImage;

function afA03LoadArt(){
  if(!afA03ArtImage){
    afA03ArtImage=new Image();
    afA03ArtImage.decoding='async';
    afA03ArtImage.src=afA03ArtData.src;
  }
  return afA03ArtImage;
}

function afA03Art(ctx,u,motion,now,x,y,px,alpha,facing,state,frame,moving,wind,age,recovery){
  if(!ready(afA03LoadArt()))return null;
  let index, depth=0, plantOffset=0;
  const phase=u._af285S|0;
  const progress=Math.max(0,Math.min(.999,(now-u._af285A)/Math.max(.01,u._af285B-u._af285A)));
  const dir=facing||(u.team==='ally'?1:-1);
  const delta=(x-motion.a03X)*dir;
  const stride=px*.48;
  if(moving&&motion.a03Facing===dir&&delta>0&&delta<px)
    motion.a03Gait=((motion.a03Gait||0)+delta/stride)%1;
  motion.a03X=x;
  motion.a03Facing=dir;
  let pose=state;
  if(phase===1){
    pose='dig';
    index=8+Math.min(2,Math.floor(progress*3));
    depth=Math.max(0,(progress-.48)/.52);
  }else if(phase===3&&window.__AFPA03Arrived?.(u)){
    pose='rise';
    index=progress<.49?11:0;
    depth=Math.max(0,.56-progress*1.9);
  }else if(phase===0&&state==='attack'&&age>=0&&age<recovery){
    // F6 is contact; reserve one render interval before the recovery cells.
    const recover=Math.max(0,(age-.056)/Math.max(.01,recovery-.056));
    index=30+Math.min(5,Math.floor(recover*6));
  }else if(phase===0&&state==='attack'&&wind){
    const windRatio=(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt);
    index=24+Math.max(0,Math.min(5,Math.floor(windRatio*6)));
  }else if(state==='walk'){
    const gait=(motion.a03Gait||0)*12;
    index=12+Math.floor(gait);
    plantOffset=(gait%1-.5)*stride/12;
  }else if(state==='hurt'){
    index=4+[0,1,1,2,2,3,3,3][frame];
  }else{
    pose='idle';
    index=[0,1,2,3,2,1][Math.floor(now*7)%6];
  }

  const {cell, height:referenceHeight, boxes}=afA03ArtData;
  const [left,top,width,height,sole]=boxes[index];
  const scale=px/referenceHeight;
  const planted=pose==='walk'||pose==='idle';
  if(planted!==motion.a03Planted){
    motion.a03BlendAt=now;
    motion.a03Blend=Math.max(-.07,Math.min(.07,(motion.a03Top||sole)/sole-1));
    motion.a03Planted=planted;
  }
  const stretch=1+Math.max(0,1-(now-motion.a03BlendAt)/.09)*motion.a03Blend;
  motion.a03Top=sole*stretch;
  const offset=depth*sole;
  const visible=depth>0?Math.max(0,sole-offset):height;
  ctx.save();
  ctx.globalAlpha*=alpha;
  ctx.translate(x,y);
  ctx.scale(-dir,1);
  if(visible>0)ctx.drawImage(afA03ArtImage,(index%4)*cell+left,Math.floor(index/4)*cell+top,width,visible,
    (left-cell/2)*scale+plantOffset,(-sole+offset)*scale*stretch,width*scale,visible*scale*stretch);
  ctx.restore();
  return {top:(sole-offset)*scale*stretch,muzzleX:x+dir*px*.30,muzzleY:y-px*.48,state:pose,frame,a03Art:index};
}
