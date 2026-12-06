// Persistent native burn only. This authored sheet is a renderer asset, not a new damage effect.
const afV310CinderAtlas=new Image();
afV310CinderAtlas.src='data:image/webp;base64,__CINDER_ATLAS__';
function afV310Cinder(u,v,now,d){
 if(d.until<=now||!afV310CinderAtlas.complete||afV310CinderAtlas.naturalWidth!==480||
    afV310CinderAtlas.naturalHeight!==60||u._afBattleGhost)return false;
 const scale=Math.max(18,Math.min(29,v.px*.65)),side=u.team==='ally'?-1:1;
 const frame=Math.floor(now*(LOW_POWER_DEVICE?12:20)+((Number.isFinite(u.uid)?u.uid:0)%10))%10;
 const x=v.x+side*v.px*.51,y=v.y-v.top*.20;
 ctx.save();
 try{
  ctx.translate(x,y);if(side===1)ctx.scale(-1,1);
  ctx.globalAlpha=Math.min(1,(d.until-now)/.18)*.92;
  ctx.drawImage(afV310CinderAtlas,frame*48,0,48,60,-scale*.5,-scale*.86,scale,scale*1.25);
 }finally{ctx.restore();}
 return true;
}
function afV310M46OwnPoison(u,d){
 const m=afM46Poison.get(u);
 return !u._afBattleGhost&&m?.dot===d&&d.source===m.u;
}
