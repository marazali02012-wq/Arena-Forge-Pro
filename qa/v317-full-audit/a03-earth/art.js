const afA03ArtData = __A03_ART_DATA__;
let afA03ArtImage;

function afA03Art(ctx,u,now,x,y,px,alpha,facing,state,frame){
  let index, depth=0;
  const phase=u._af285S|0;
  const progress=Math.max(0,Math.min(.999,(now-u._af285A)/Math.max(.01,u._af285B-u._af285A)));
  if(phase===1){
    index=8+Math.min(2,Math.floor(progress*3));
    depth=Math.max(0,(progress-.48)/.52);
  }else if(phase===3&&window.__AFPA03Arrived?.(u)){
    index=progress<.49?11:0;
    depth=Math.max(0,.56-progress*1.9);
  }else if(state==='idle'){
    index=[0,1,2,3,2,1][Math.floor(now*7)%6];
  }else if(state==='hurt'){
    index=4+[0,1,1,2,2,3,3,3][frame];
  }else return null;

  if(!afA03ArtImage){
    afA03ArtImage=new Image();
    afA03ArtImage.decoding='async';
    afA03ArtImage.src=afA03ArtData.src;
  }
  if(!ready(afA03ArtImage))return null;
  const [left,top,width,height]=afA03ArtData.boxes[index];
  const scale=px/afA03ArtData.height;
  const offset=depth*height*scale;
  const visible=Math.max(0,height-offset/scale);
  const dir=facing|| (u.team==='ally'?1:-1);
  ctx.save();
  ctx.globalAlpha*=alpha;
  ctx.translate(x,y);
  ctx.scale(-dir,1);
  if(visible>0)ctx.drawImage(afA03ArtImage,(index%4)*192+left,Math.floor(index/4)*192+top,width,visible,
    (left-96)*scale,-height*scale+offset,width*scale,visible*scale);
  ctx.restore();
  return {top:visible*scale,muzzleX:x+dir*px*.30,muzzleY:y-px*.48,state,frame,a03Art:index};
}
