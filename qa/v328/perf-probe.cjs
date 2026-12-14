'use strict';
// QA only: prepare a separate, local R4 HTML copy for real-clock rAF sampling.
// No mutation of game rules, no manual tick, no graphics flags, no deployment.
// Usage: node qa/v328/perf-probe.cjs EXACT_R4.html NEW_QA_COPY.html
// In an isolated offline bot battle, DevTools: __v328Perf.start(30); later copy(JSON.stringify(__v328Perf.report())).
// Repeat 60 and 120 in comparable conditions. Full physical GPU/CPU/RSS needs Android Perfetto/ADB.
const fs=require('node:fs'),crypto=require('node:crypto');
const PIN="c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743", MARKER="})();\n\n\n\n</script>\n<script id=\"v246HeroicHomeLayout\">";
function summarize(frames){
 const groups={all:[],10:[],20:[],30:[],50:[]};
 for(let i=1;i<frames.length;i++){
  const a=frames[i-1],b=frames[i],dt=b[0]-a[0];
  if(!Number.isFinite(dt)||dt<=0)throw Error("invalid frame timestamp");
  groups.all.push(dt);
  if(a[1]===b[1]&&Object.prototype.hasOwnProperty.call(groups,String(b[1])))groups[b[1]].push(dt);
 }
 return Object.fromEntries(Object.entries(groups).map(([key,v])=>{
  if(!v.length)return [key,{intervals:0,observedSeconds:0,meanFps:null,p50Ms:null,p95Ms:null,over33ms:null,over16ms:null}];
  const sum=v.reduce((a,b)=>a+b,0),s=v.slice().sort((a,b)=>a-b),p=x=>s[Math.ceil(x*s.length)-1];
  return [key,{intervals:v.length,observedSeconds:sum/1000,meanFps:1000*v.length/sum,p50Ms:p(.5),p95Ms:p(.95),over33ms:v.filter(x=>x>1000/30).length,over16ms:v.filter(x=>x>1000/60).length}];
 }));
}
function install(read){
 let current=null,raf=0,observer=null;
 const onVisibility=()=>{if(document.visibilityState!=="visible")stop("hidden");};
 const onPageHide=()=>stop("page-hidden");
 function stop(reason){
  if(!current||current.status!=="recording")return;
  current.status=reason;
  cancelAnimationFrame(raf);
  document.removeEventListener("visibilitychange",onVisibility);
  window.removeEventListener("pagehide",onPageHide);
  if(observer){for(const e of observer.takeRecords())current.longTasks.push([e.startTime,e.duration]);observer.disconnect();observer=null;}
 }
 function sample(t){
  if(!current||current.status!=="recording")return;
  const s=read();
  if(document.visibilityState!=="visible"){stop("hidden");return;}
  if(!s.playing||s.paused||s.mode!==current.mode){stop("battle-ended-or-paused");return;}
  const f=current.frames;
  if(!f.length)current.first=t;
  f.push([t,s.units]);
  if(!current.memory.length||t-current.memory[current.memory.length-1][0]>=1000){
   const m=performance.memory;
   current.memory.push([t,m&&Number.isFinite(m.usedJSHeapSize)?m.usedJSHeapSize:null]);
  }
  if(t-current.first>=current.seconds*1000){stop("duration-complete");return;}
  raf=requestAnimationFrame(sample);
 }
 return Object.freeze({
  start(seconds){
   if(![30,60,120].includes(seconds))throw Error("choose 30, 60 or 120 seconds");
   if(current?.status==="recording")throw Error("stop or finish current recording first");
   const s=read();
   if(!s.playing||s.paused||document.visibilityState!=="visible")throw Error("active visible unpaused battle required");
   current={status:"recording",seconds,mode:s.mode,width:s.width,height:s.height,dpr:devicePixelRatio,ua:navigator.userAgent,frames:[],memory:[],longTasks:[],longTaskSupported:false};
   try{if(PerformanceObserver.supportedEntryTypes.includes("longtask")){
     observer=new PerformanceObserver(list=>{for(const e of list.getEntries())current.longTasks.push([e.startTime,e.duration]);});
     observer.observe({entryTypes:["longtask"]});current.longTaskSupported=true;
   }}catch(e){observer=null;}
   document.addEventListener("visibilitychange",onVisibility);
   window.addEventListener("pagehide",onPageHide);
   raf=requestAnimationFrame(sample);
   return {status:current.status,seconds,mode:s.mode};
  },
  stop(){stop("manual-stop");},
  report(){
   if(!current)throw Error("no recording");
   return { ...current, frames:current.frames.slice(), memory:current.memory.slice(), longTasks:current.longTasks.slice(), metrics:summarize(current.frames), limitations:"rAF callback timing, not GPU presentation FPS; JS heap only, not RSS; exact count intervals can be sparse; no automatic acceptance; no forced unit creation."};
  }
 });
}
function inject(src,marker,probe){
 if(src.includes("window.__v328Perf"))throw Error("probe already present");
 if(src.split(marker).length!==2)throw Error("expected exactly one R4 anchor");
 return src.replace(marker,probe+"\n"+marker);
}
const probe=';window.__v328Perf=(()=>{'+summarize.toString()+';return ('+install.toString()+')(()=>({playing,battlePaused,paused:battlePaused,mode:gameMode,width:W,height:H,units:units.filter(u=>u.hp>0&&!u.isBarrier).length}));})();';
function main(){const [input,output]=process.argv.slice(2);if(!input||!output)throw Error('EXACT_R4.html and NEW_QA_COPY.html required');const bytes=fs.readFileSync(input);if(crypto.createHash('sha256').update(bytes).digest('hex')!==PIN)throw Error('wrong exact R4 source');const text=bytes.toString('utf8');if(!Buffer.from(text,'utf8').equals(bytes))throw Error('not lossless UTF-8');fs.writeFileSync(output,inject(text,MARKER,probe),{flag:'wx'});console.log('QA copy only: '+output);}
module.exports={summarize,inject,PIN,MARKER};if(require.main===module)main();
