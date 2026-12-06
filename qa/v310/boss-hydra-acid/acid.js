// Renderer-only provenance: use identity of the actual retained poison record.
const afV310HydraDose=new WeakSet();
const afV310HydraAtlas=new Image();
afV310HydraAtlas.src='data:image/webp;base64,__ACID_ATLAS__';
function afV310HydraDraw(u,v,now,d){
 if(!afV310HydraDose.has(d)||u._afBattleGhost||d.until<=now||
    !afV310HydraAtlas.complete||afV310HydraAtlas.naturalWidth!==800||
    afV310HydraAtlas.naturalHeight!==52)return false;
 const w=Math.max(24,Math.min(42,v.px*.97)),side=u.team==='ally'?1:-1;
 const f=(Math.floor(now*(LOW_POWER_DEVICE?10:16))+Math.abs(Number(u.uid)||0))%10;
 ctx.save();
 try{
  ctx.translate(v.x+side*v.px*.46,v.y-v.top*.08);
  if(side<0)ctx.scale(-1,1);
  ctx.globalAlpha=Math.min(1,(d.until-now)/.20)*.94;
  ctx.drawImage(afV310HydraAtlas,f*80,0,80,52,-w*.48,-w*.55,w,w*.65);
 }finally{ctx.restore();}
 return true;
}
