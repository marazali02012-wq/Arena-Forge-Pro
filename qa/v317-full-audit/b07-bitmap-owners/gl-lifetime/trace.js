(()=>{
 const raw=window.__AF39.replay;
 window.__b07ReplayCapture=[];
 window.__b07ReplayPool=()=>afBatchBitmapPool?.stats();
 window.__AF39.replay=function(...a){
  __b07ReplayCapture.push({pool:__b07ReplayPool(),playing});
  const called=raw.apply(this,a);
  __b07ReplayCapture.push({pool:__b07ReplayPool(),playing,called});
  return called;
 };
})();
window.__b07FrameTimes=[];
window.__b07BeginFrames=()=>{window.__b07FrameTimes=[];};
(function f(prev){requestAnimationFrame(t=>{
 if(window.__AF39?.playing()&&prev&&window.__b07FrameTimes.length<30000)window.__b07FrameTimes.push(t-prev);
 f(t);
});})(0);

window.__b07CanvasOwners=()=>{
 const rgba=(o)=>(Number(o?.width)||0)*(Number(o?.height)||0)*4;
 const natural=(o)=>(Number(o?.naturalWidth)||0)*(Number(o?.naturalHeight)||0)*4;
 const a=Object.entries(AF342_ARENA_ART).filter(([,v])=>v.loaded);
 const sprites=Array.from(AF320_CACHE.values());
 return {mode:gameMode,playing,
  battlefieldBytes:rgba(battlefieldCacheCanvas),
  arenaLoadedKeys:a.map(([k])=>k).sort(),
  arenaDecodedRGBAEstimate:a.reduce((n,[,r])=>n+natural(r.image),0),
  bakedSpriteCanvasBytes:sprites.reduce((n,o)=>n+rgba(o),0),
  bakedSpriteCanvasCount:sprites.length,
  outline:AF321.partOutlineStats()};
};
