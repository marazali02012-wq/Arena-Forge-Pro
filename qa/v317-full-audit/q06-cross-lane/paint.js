(()=>{
 const oldDraw=draw,oldFlush=AF321.flush,oldAtlas=afpDrawAtlasUnit,events=[];
 let frame=null;
 const giantType='af37_tas_devi',smallType='afn_zincir_kiran';
 AF321.flush=function(...args){if(frame&&AF321.queueLength()>0)frame.sequence.push('gl');return oldFlush.apply(this,args)};
 afpDrawAtlasUnit=function(u,...args){const ok=oldAtlas.call(this,u,...args);if(frame&&ok&&u.heroType===smallType)frame.sequence.push('atlas');return ok;};
 draw=function(...args){
   const g=playing&&units.find(u=>u.heroType===giantType&&u.hp>0),s=g&&units.find(u=>u.heroType===smallType&&u.hp>0&&u.team!==g.team);
   if(g&&s&&g.lane!==s.lane&&events.length<240){
     const gx=laneX(g.x),sx=laneX(s.x),gy=laneY(g.lane,gx),sy=laneY(s.lane,sx),gp=af320BodyPx(af320Resolve(g),g.lane),sp=af320BodyPx(af320Resolve(s),s.lane);
     if(Math.abs(gx-sx)<(gp+sp)*.24&&Math.max(gy-gp,sy-sp)<Math.min(gy,sy))frame={elapsed,g:{lane:g.lane,x:gx,y:gy,px:gp,hp:g.hp},s:{lane:s.lane,x:sx,y:sy,px:sp,hp:s.hp},sequence:[],mode:af321Mode};
   }
   try{return oldDraw.apply(this,args);}finally{if(frame){if(frame.sequence.includes('atlas')&&frame.sequence.includes('gl'))events.push(frame);frame=null;}}
 };
 window.__qaOverlap=()=>events;
})();
