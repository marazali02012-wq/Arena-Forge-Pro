// Visual-only receipt of the most recent Kor Yemini buff; never used in combat math.
const afV310Vow=new WeakMap();
const afV310VowAtlas=new Image();
afV310VowAtlas.src=__VOW_ATLAS__;
function afV310DrawVow(u,v,now){
 const born=afV310Vow.get(u);
 if(born===undefined||now-born<.60||u._afBattleGhost||u.buffDamage!==1.3||
    !(u.buffUntil>now)||!afV310VowAtlas.complete||afV310VowAtlas.naturalWidth!==768||
    afV310VowAtlas.naturalHeight!==80)return false;
 const dir=u.team==='ally'?1:-1,w=Math.max(23,Math.min(38,v.px*.57)),h=w*80/96;
 const x=v.x+dir*v.px*.49-w*.5,y=v.y-v.top*.08-h*.79;
 const f=Math.floor((now-born)*(LOW_POWER_DEVICE?7:11))%8;
 ctx.save();try{
  ctx.globalAlpha=.97*Math.min(1,(now-born-.57)/.20,(u._af327BuffUntil-now)/.24);
  ctx.drawImage(afV310VowAtlas,96*f,0,96,80,x,y,w,h);
 }finally{ctx.restore();}
 return true;
}
