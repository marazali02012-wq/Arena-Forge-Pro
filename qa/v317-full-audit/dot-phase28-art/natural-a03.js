/* Test-only observer. No simulation steps, entities, HP or abilities injected. */
window.qaA03Natural=(()=>{
 const spawnReceipts=new WeakMap();
 const type='afn_toprak_yarici', events=[], frames=[], hits=[], pictures={};
 let row=null, drawLabel=null, done=null, last=-1, frameTime=-1, cachedL=[], cachedG=[], cachedB=[];
 const round=(v)=>Number.isFinite(v)?+v.toFixed(4):null;
 const spawn=af332OnAllySpawn;
 af332OnAllySpawn=function(u,...args){const result=spawn.call(this,u,...args);
   if(u?.heroType===type){ const receipt={t:elapsed,uid:u.uid??null,lane:u.lane,team:u.team};events.push(receipt);spawnReceipts.set(u,receipt);}
   return result;
 };
 function reset(){if(frameTime===elapsed)return; frameTime=elapsed; cachedL=[];cachedG=[];cachedB=[];}
 const vfxLabel=AF285_VFX.label;
 AF285_VFX.label=function(f,...args){
   const prior=drawLabel;drawLabel=f.card===type?f:null;
   try{return vfxLabel.call(this,f,...args);}finally{drawLabel=prior;}
 };
 const label=af285Text;
 af285Text=function(x,y,txt,fill,size){
   if(txt==='TOPRAK ÇIKIŞI'){
     reset();
     const owner=drawLabel&&af310RamLabelOwners.get(drawLabel), pin=drawLabel&&af310DenseCaptionPins.get(drawLabel);
     cachedL.push({x:round(x),y:round(y),size,alpha:round(ctx.globalAlpha),text:txt,uid:owner?.uid??null,
       ownerX:owner?round(laneX(owner.x)):null,lane:drawLabel?.lane??null,pin:pin?[pin.x,pin.y]:null});
   }
   return label.call(this,x,y,txt,fill,size);
 };
 const earth=afA03Ground;
 afA03Ground=function(lane,x,p,dir,entry){
   const result=earth.call(this,lane,x,p,dir,entry);
   if(af310EarthImage?.naturalWidth===512){reset();cachedG.push({lane,x:round(x),entry:!!entry});}
   return result;
 };
 const area=af285AreaHit;
 af285AreaHit=function(u,...args){
   const pre=u.heroType===type?new Map(units.map(v=>[v,v.hp])):null;
   const result=area.call(this,u,...args);
   if(pre)hits.push({t:elapsed,uid:u.uid,lane:u.lane,radius:args[1],loss:result.map(v=>round(pre.get(v.v)-v.v.hp)),targets:result.length});
   return result;
 };
 function observeBody(u,result) {
   if(u.heroType===type&&result){reset();cachedB.push({uid:u.uid,frame:result.frame,art:result.a03Art??null});}
 }
 function observe(){
   if(playing&&elapsed!==last){
     last=elapsed;
     const actors=units.filter(u=>u.heroType===type).map(u=>{const receipt=spawnReceipts.get(u);if(receipt)receipt.uid=u.uid;return {uid:u.uid,lane:u.lane,x:round(u.x),px:round(laneX(u.x)),hp:u.hp,
       tunnel:u._af285TunnelUntil>elapsed,phase:u._af285S||0,arrived:window.__AFPA03Arrived?.(u)===true,team:u.team};});
     if(actors.length){
       reset();
       row={t:round(elapsed),actors,labels:cachedL,ground:cachedG,bodies:cachedB,tickErrors:window.__arenaForgeTickErrors||0};
       frames.push(row);
       for(const a of actors.filter(v=>v.team==='ally')){
         const tag=a.tunnel?(cachedL.some(l=>l.alpha>.05)?'tunnel-label':'tunnel'):a.arrived?'exit':a.phase===1?'dig':'walk-idle';
         const key=a.lane+'-'+tag;
         if(!pictures[key]&&((tag!=='tunnel'&&tag!=='tunnel-label')||cachedG.some(g=>!g.entry&&g.lane===a.lane)))
           pictures[key]=canvas.toDataURL('image/webp',.86);
       }
     }
   }
   requestAnimationFrame(observe);
 }
 return {
   observeBody,
   start(){
      // Test account set-up only: 12 existing, nonduplicated playable cards;
      // access is pre-seeded so GUI deployment is tested rather than unlock.
      if(!PREP_HERO_TYPES.includes(type)||!Array.isArray(preparedDeckTypes))return {missing:true};
      profile.afp182PremiumMinionsOwned={...(profile.afp182PremiumMinionsOwned||{}),[type]:true};
      afp182EnforcePremiumLocks();
      profile.unlocked[type]=true;
      if(!preparedDeckTypes.includes(type))preparedDeckTypes=[type,...preparedDeckTypes].slice(0,12);
      profile.preparedDeckTypes=preparedDeckTypes.slice();
      preparedDeckPresets[activeDeckPresetIndex]=preparedDeckTypes.slice();
      af333OnCards();
      const prev=window.__AF39OnEnd; window.__AF39OnEnd=function(...args){done=args[0];return prev?.apply(this,args);};
      window.__afVsPass=true;window.__AFPQueueFallbackBypass=true;
      try{__AFP171Bridge.startGame('arena');}
      finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
      requestAnimationFrame(observe);
      return {cost:energyCost(type),deck:preparedDeckTypes,liveDeck:Object.values(battleCardMap).map(c=>c.type),playing};
   },
   status(){return {done,t:elapsed,playing,laneY:window.__AFP295Debug.snap().lanes,events:events.slice(),
      exits:frames.some(r=>r.actors.some(a=>a.arrived&&a.team==='ally')),
      label:frames.some(r=>r.labels.length&&r.actors.some(a=>a.tunnel&&a.team==='ally')),
      enemyFront:[0,1,2].map(lane=>Math.min(2,...units.filter(u=>u.team==='enemy'&&u.lane===lane&&u.hp>0&&u.x>.49&&!u.isBarrier).map(u=>u.x))),energy:[gold,energyCap],renderer:af321Mode,errors:window.__arenaForgeTickErrors||0};},
   report(){return {frames,hits,pictures};}
 };
})();
