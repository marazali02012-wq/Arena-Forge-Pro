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
  let first=null,lastRaf=null,lastHeap=null,next,start=performance.now(),lastReport=-5000,pending=null,reportError=null,maxGap=0;
  // Optional QA host binding: small durable checkpoints, not game state or full images.
  const progress=(phase,elapsed)=>{
   if(typeof window.__v328ReportProgress!=='function'||pending)return;
   const snapshot={phase,count,seconds,elapsed_ms:elapsed,frames:frame.length,draws:draws.length,
     heap_bytes:heapNow(),max_gap_ms:maxGap,draw_errors:window.__afDrawErrors??0,tick_errors:window.__arenaForgeTickErrors??0};
   try{pending=Promise.resolve(window.__v328ReportProgress(snapshot)).catch(e=>{reportError=String(e);}).finally(()=>{pending=null;});}
   catch(e){reportError=String(e);}
  };
  const obs=new PerformanceObserver(list=>{for(const x of list.getEntries())long.push(x.duration);});
  try{obs.observe({type:'longtask'});}catch(_){}
  try{
   units=drawFixture;window.__v328SectionTotals=Object.create(null);
   progress('start',0);
   await new Promise((resolve,reject)=>{
    const step=t=>{
      if(reportError){reject(Error('checkpoint failed: '+reportError));return;}
      if(document.visibilityState==='hidden'){reject(Error('fixture became hidden'));return;}
      if(first===null)first=t;
      if(lastRaf!==null){const gap=t-lastRaf;frame.push([t-first,gap]);maxGap=Math.max(maxGap,gap);}
      if(lastHeap===null||t-lastHeap>=1000){lastHeap=t;heap.push([t-first,heapNow()]);}
      lastRaf=t;
      try{const a=performance.now();draw(1/60);draws.push([t-first,performance.now()-a]);}
      catch(e){reject(e);return;}
      if(t-first-lastReport>=5000&&!pending){lastReport=t-first;progress('sample',t-first);}
      if(t-first>=seconds*1000){resolve();return;}
      next=requestAnimationFrame(step);
    };next=requestAnimationFrame(step);
   });
   // Capture before finally restores original actors; outside timed measurement.
   const wall_ms=performance.now()-start;
   if(pending)await pending;
   if(reportError)throw Error('checkpoint failed: '+reportError);
   progress('measurement-complete',lastRaf-first);
   if(pending)await pending;
   if(reportError)throw Error('checkpoint failed: '+reportError);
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
