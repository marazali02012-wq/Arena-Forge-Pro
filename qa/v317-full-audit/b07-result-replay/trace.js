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
