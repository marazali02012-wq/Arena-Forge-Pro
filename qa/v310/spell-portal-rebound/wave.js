// Visual provenance only. Never writes to the authoritative burn record.
const afV310WaveBurn=new WeakMap();
const afV310WaveAtlas=new Image();
afV310WaveAtlas.src='data:image/webp;base64,@ATLAS@';
function afV310MarkWaveBurn(before,after,dps,dur){
 if(!after||after.dps!==dps)return;
 const old=afV310WaveBurn.get(after);
 if(before!==after||old>elapsed)
  afV310WaveBurn.set(after,Math.max(old||0,Math.min(after.until,elapsed+dur)));
}
function afV310DrawWaveBurn(u,v,now,d){
 const until=Math.min(afV310WaveBurn.get(d)||0,d.until);
 if(until<=now||u._afBattleGhost||!afV310WaveAtlas.complete||
    afV310WaveAtlas.naturalWidth!==960||afV310WaveAtlas.naturalHeight!==80)return false;
 const w=Math.max(38,Math.min(57,v.px*1.22)),h=w*80/96,dir=u.team==='ally'?-1:1;
 const phase=Math.floor(now*(LOW_POWER_DEVICE?10:16))+Math.abs(Math.trunc(Number(u.uid)||0));
 ctx.save();
 try{
  ctx.translate(v.x+dir*v.px*.49,v.y-v.top*.15);
  if(dir<0)ctx.scale(-1,1);
  ctx.globalAlpha=Math.min(1,(until-now)/.23)*.94;
  ctx.drawImage(afV310WaveAtlas,(phase%10)*96,0,96,80,-w*.47,-h*.75,w,h);
 }finally{ctx.restore();}
 return true;
}
