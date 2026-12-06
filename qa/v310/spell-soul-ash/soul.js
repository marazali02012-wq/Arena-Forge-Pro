 // Presentation phase inside the native curse renderer: no mutation of the effect.
 const afV310SoulAtlas=new Image();
 afV310SoulAtlas.src='data:image/webp;base64,@ATLAS@';
 function afV310DrawSoulAsh(u,effect,age){
   if(age<.44||!afV310SoulAtlas.complete||afV310SoulAtlas.naturalWidth!==960||
      afV310SoulAtlas.naturalHeight!==70)return false;
   const v=u._vis,w=Math.max(36,Math.min(56,v.px*1.18)),h=w*70/96,dir=u.team==='ally'?-1:1;
   const k=(Math.floor((age-.44)*(LOW_POWER_DEVICE?10:15))+Math.abs(Math.trunc(Number(u.uid)||0)))%10;
   ctx.save();
   try{
     ctx.translate(v.x+dir*v.px*.47,v.y-v.top*.14);
     if(dir<0)ctx.scale(-1,1);
     ctx.globalAlpha=.96*Math.min(1,(effect.until-elapsed)/.28);
     ctx.drawImage(afV310SoulAtlas,k*96,0,96,70,-.47*w,-.66*h,w,h);
   }finally{ctx.restore();}
   return true;
 }
