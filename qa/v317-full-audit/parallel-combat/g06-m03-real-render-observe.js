/* QA ONLY. Wraps the original runtime for observation. Does not set a render mode, disable
   art, patch unit visibility, call a special, write simulated HP, or change game time. */
(()=>{
 'use strict'; const events=[], card='af37_orman_okcu'; let fxFrame=null, frame=0, active=false, max=2400;
 const out=(key,data)=>{if(active&&events.length<max)events.push({key,t:elapsed,frame,...data});};
 const kind=u=>{const k=af320Resolve(u).kind,r=AF321.kinds[k];return {name:k,registered:!!r,assetReady:!!r?.ready,assetFailed:!!r?.failed,sourceReady:!!r?.img?.complete,naturalWidth:r?.img?.naturalWidth||0};};
 const pose=u=>{const r=u?._af321;return !!(r?.K&&r?.M&&r?.V);};
 const actor=u=>({uid:u.uid||0,lane:u.lane,team:u.team,bodyVisible:!!u._vis,hasPose:pose(u),health:u.hp,
                   hidden:!!af264Hidden(u),captive:!!u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed,renderer:af321Mode,rig:kind(u)});
 const origDraw=draw;
 draw=function(...args){if(active)frame++;return origDraw.apply(this,args);};
 const origLegacy=af320DrawHeroLegacy;
 af320DrawHeroLegacy=function(u,...args){
   const ans=origLegacy.call(this,u,...args);
   if(active&&u.heroType===card&&!u._afBattleGhost)out('legacyBody',actor(u));
   return ans;
 };
 const origEmit=af285Emit;
 af285Emit=function(k,u,...args){
   const ans=origEmit.call(this,k,u,...args);
   if(k==='scout_arrow'&&u?.heroType===card&&ans)out('realCast',{...actor(u),event:ans.id??null,origin:ans.x0,target:ans.b??null});
   return ans;
 };
 const origDamage=af285Dmg;
 af285Dmg=function(u,v,...args){
   const before=v?.hp,ret=origDamage.call(this,u,v,...args);
   if(u?.heroType===card&&v?.hp<before)out('realSpecialDamage',{uid:u.uid||0,target:v.uid||0,before,after:v.hp});
   return ret;
 };
 const origFx=AF285_VFX.scout_arrow;
 AF285_VFX.scout_arrow=function(f,p){
   if(!active||f.card!==card)return origFx.call(this,f,p);
   const prev=fxFrame;fxFrame={event:f.id??null,p,source:f.a??null,target:f.b??null,
     role:window.__AFPOnlineContext?.active?(window.__AFPOnlineContext.authority?'authority':'follower'):'offline'};
   const u=units.find(u=>u.heroType===card&&u.team===f.team&&u.lane===f.lane&&u.hp>0&&(!f.a||u.uid===f.a));
   out('scoutFx',{...fxFrame,actor:u?actor(u):null});
   try{return origFx.call(this,f,p);}finally{fxFrame=prev;}
 };
 const origShot=af321DrawShot;
 af321DrawShot=function(q,...args){
   if(fxFrame&&q.kind==='arrow'&&q.color==='#b3efff')out('arrowDraw',{...fxFrame,xy:args.slice(0,4)});
   return origShot.call(this,q,...args);
 };
 window.qaG06Observe=Object.freeze({
   start(){events.length=0;frame=0;active=true;},
   snapshot(){return {...{href:location.href,ua:navigator.userAgent,low:LOW_POWER_DEVICE,mode:af321Mode,
     glDiag:AF321.diag.gl,glError:AF321.diag.glError||'',overflow:events.length>=max},events:events.slice()};},
   stop(){active=false;return this.snapshot();}
 });
})();
