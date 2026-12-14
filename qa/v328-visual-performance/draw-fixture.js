function __v328Section(tag,run){
 const map=window.__v328SectionTotals;if(!map)return run();
 const start=performance.now();try{return run();}finally{const a=map[tag]||(map[tag]=[0,0]);a[0]++;a[1]+=performance.now()-start;}
}
// QA-only in gameplay closure. Normal simulation is stopped before each copied-actor render sample.
window.__v328RenderFixture=async function(count,seconds){
  if(!playing||!Array.isArray(units))throw Error('require a real active scene');
  if(![10,20,30,50].includes(count)||!(seconds>0&&seconds<=120))throw Error('fixture limits');
  const source=units.filter(u=>u.hp>0&&!u.isBarrier&&!u.isBoss);
  if(source.length<4||!source.some(u=>u.team==='enemy')||!source.some(u=>u.team==='ally'))throw Error('missing real actor templates');
  const original=units;if(typeof af316Raf!=='undefined'&&af316Raf)cancelAnimationFrame(af316Raf);
  const drawFixture=Array.from({length:count},(_,i)=>{
    const b=source[i%source.length];
    return {...b,x:.19+(i%17)*.037,lane:i%3,hp:b.hp,maxHp:b.maxHp};
  });
  const frame=[],draws=[],long=[],heap=[],heapNow=()=>performance.memory?.usedJSHeapSize??null;
  let first=0,lastRaf=0,lastHeap=0,next,start=performance.now();
  const obs=new PerformanceObserver(list=>{for(const x of list.getEntries())long.push(x.duration);});
  try{obs.observe({type:'longtask'});}catch(_){}
  try{
   units=drawFixture;window.__v328SectionTotals=Object.create(null);
   await new Promise((resolve,reject)=>{
    const step=t=>{
      if(!first)first=t;
      if(lastRaf)frame.push([t-first,t-lastRaf]);
      if(t-lastHeap>=1000){lastHeap=t;heap.push([t-first,heapNow()]);}
      lastRaf=t;
      try{const a=performance.now();draw(1/60);draws.push([t-first,performance.now()-a]);}
      catch(e){reject(e);return;}
      if(t-first>=seconds*1000){resolve();return;}
      next=requestAnimationFrame(step);
    };next=requestAnimationFrame(step);
   });
   // Capture before finally restores original actors; outside timed measurement.
   const wall_ms=performance.now()-start;
   const canvas=document.querySelector('#game');
   if(units!==drawFixture||units.length!==count||!canvas||typeof canvas.toDataURL!=='function')throw Error('fixture evidence unavailable');
   const canvasPng=canvas.toDataURL('image/png');
   if(!canvasPng.startsWith('data:image/png;base64,'))throw Error('fixture canvas capture failed');
   return {count,seconds,frame,draws,long,heap,wall_ms,templates:source.length,canvasPng,canvasWidth:canvas.width,canvasHeight:canvas.height,
      renderMode:typeof af321Mode==='undefined'?null:af321Mode,drawErrors:window.__afDrawErrors??0,
      sections:window.__v328SectionTotals??null,
      renderer:document.querySelector('#game')?.width??0,tickErrors:window.__arenaForgeTickErrors??0};
  }finally{if(next)cancelAnimationFrame(next);obs.disconnect();units=original;window.__v328SectionTotals=null;}
};
