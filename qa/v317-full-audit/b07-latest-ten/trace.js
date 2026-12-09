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
