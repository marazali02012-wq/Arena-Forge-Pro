// Presentation only: keep provenance off the shared authoritative burn record.
const afV310MeteorMarks=new WeakMap();
const afV310MeteorAtlas=new Image();
afV310MeteorAtlas.src='data:image/webp;base64,@ATLAS@';
function afV310MarkMeteor(before,after,dps,dur){
 if(!after||after.dps!==dps)return;
 const prev=afV310MeteorMarks.get(after);
 if(before!==after||prev?.until>elapsed)
  afV310MeteorMarks.set(after,{start:before!==after?elapsed:prev.start,until:Math.max(prev?.until||0,Math.min(after.until,elapsed+dur))});
}
function afV310DrawMeteor(u,v,now,d){
 const mark=afV310MeteorMarks.get(d);
 if(!mark||now-mark.start<.44||Math.min(mark.until,d.until)<=now||u._afBattleGhost||
    !afV310MeteorAtlas.complete||afV310MeteorAtlas.naturalWidth!==960||afV310MeteorAtlas.naturalHeight!==76)return false;
 const w=Math.max(37,Math.min(58,v.px*1.26)),h=w*76/96,dir=u.team==='ally'?-1:1;
 const f=(Math.floor((now-mark.start-.44)*(LOW_POWER_DEVICE?10:16))+Math.abs(Math.trunc(Number(u.uid)||0)))%10;
 ctx.save();
 try{
  ctx.translate(v.x+dir*v.px*.48,v.y-v.top*.09);
  if(dir<0)ctx.scale(-1,1);
  ctx.globalAlpha=.97*Math.min(1,(Math.min(mark.until,d.until)-now)/.21);
  ctx.drawImage(afV310MeteorAtlas,f*96,0,96,76,-w*.48,-h*.70,w,h);
 }finally{ctx.restore();}
 return true;
}
