/* Test-only: do not change any production draw, VS, timing, or login decisions. */
window.afEntryWatch=(()=>{
 let active=false,t0=0,events={};
 function mark(k){if(!Object.prototype.hasOwnProperty.call(events,k))events[k]=+(performance.now()-t0).toFixed(2);}
 new MutationObserver(ms=>{
   if(active&&ms.some(m=>Array.from(m.removedNodes).some(n=>n.id==='af332Vs')))mark('vsRemoved');
 }).observe(document.body,{childList:true});
 const realBackground=drawBackground;
 drawBackground=function(...args){
   const v=realBackground.apply(this,args);
   if(active&&playing){
     mark('firstBackground');
     if(window.__AFPBattleSceneFrameReady)mark('frameReadyFlag');
     if(battlefieldCacheCanvas&&battlefieldCacheKey)mark('realArenaArt');
     else mark('placeholderBackground');
     if(document.getElementById('af332Vs')?.classList.contains('is-out'))mark('fadeObserved');
   }
   return v;
 };
 return {
   start(){
     if(playing||active)throw Error('isolated idle guest required');
     profile.trophies=0;profile.battles=0;window.__afSeed=51150;
     active=true;t0=performance.now();
     startGame('duel');
     mark('entryReturned');
     return true;
   },
   state(){
     const v=document.getElementById('af332Vs');
     return {playing,mode:gameMode,eventMap:af349ArenaKeyForCurrentMode(),paintedMap:AFP295_STATE.activeKey||null,
       artSeen:Object.prototype.hasOwnProperty.call(events,'realArenaArt'),vsPresent:!!v,
       drawErrors:window.__afDrawErrors||0,engineErrors:window.__arenaForgeTickErrors||0,events};
   }
 };
})();
