'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright'),crypto=require('node:crypto');
const [out,...files]=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.afPerfRelease=(()=>{
 if(window.__qaCanvasDiag){
   const proto=CanvasRenderingContext2D.prototype;
   for(const kind of window.__qaCanvasDiag.split(',')){
     const name=(kind==='shadow'||kind==='outline')?'shadowBlur':'filter',v=(kind==='shadow'||kind==='outline')?0:'none';
     const d=Object.getOwnPropertyDescriptor(proto,name);
     if(d?.set)Object.defineProperty(proto,name,{...d,set(ignored){const selected=window.__qaCanvasDiag;
        const drop=selected==='outline'?ignored===1.25:selected==='impact'?String(ignored)==='brightness(1.24) saturate(.88)':true;
        d.set.call(this,drop?v:ignored);}});
   }
 }
 const raf=requestAnimationFrame.bind(window),stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 const roster=['af37_kilicli_asker','af37_agir_zirhli','af37_savas_muhendisi','af37_muhendis_nisanci','af37_mavi_buyucu','af37_orman_okcu','af37_ates_elementali','af37_buz_muhafizi','af37_cuce_savasci','af37_samuray','af37_alev_muhafizi','af37_tas_devi'];
 const seed=()=>{window.__afSeed=58582;af330State=58582;let x=58582;Math.random=()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296;};};
 const start=(n)=>{
   stop();seed();window.__AF321_FORCE_2D=true;window.__AFPOnlineContext=null;
   window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   if(!playing)throw Error('arena start');stop();
   if(n){
     units=[];af323Shots=[];af323Resolved=[];af285ResetBattleEffects();
     for(let i=0;i<n;i++){
       const type=roster[i%roster.length],s=heroStats(type),team=i%2?'enemy':'ally';
       const lane=Math.floor(i/2)%3,depth=Math.floor(i/6),dir=team==='ally'?1:-1;
       const u={uid:i+100,team,lane,x:.5-dir*(.054+depth*.035),hp:2500,maxHp:2500,atk:s.atk,power:s.power,
        speed:dir*s.speed,mass:s.mass,cd:.3+(i%4)*.07,attackPeriod:s.period,phase:i*.11,heroType:type,level:s.level,
        isRoster:true,isHero:false,facingDir:dir,dots:{},_af285R:Infinity};
       units.push(u);af264Start(u);
     }
   }
   last=performance.now();lastPresentedFrame=last;af316Raf=raf(tick);
 };
 const stats=(a)=>{const v=a.slice().sort((x,y)=>x-y),at=p=>+(v[Math.min(v.length-1,Math.floor(v.length*p))]||0).toFixed(2);
   return {n:v.length,p50:at(.5),p95:at(.95),p99:at(.99),over34:v.filter(x=>x>=34).length,over50:v.filter(x=>x>=50).length,max:at(1)};};
 return {run:(n,ms)=>new Promise(resolve=>{
   const oldTick=tick,oldDraw=draw,t=[],d=[],interval=[],presented=[],densities=new Set(),long=[],renderErrors=window.__afDrawErrors||0,engineErrors=window.__arenaForgeTickErrors||0;
   let base=0,renderStart=null,firstRAF=null,prior=null,prevDraw=null,peakUnits=0;
   let obs;
   try{obs=new PerformanceObserver(l=>long.push(...l.getEntries().map(x=>+x.duration.toFixed(2))));obs.observe({type:'longtask'});}catch(_){}
   draw=function(...a){const t0=performance.now();if(prevDraw!==null&&t0-base>1000)presented.push(t0-prevDraw);prevDraw=t0;densities.add(DPR);try{return oldDraw.apply(this,a)}finally{d.push(performance.now()-t0);}};
   tick=function(...a){const t0=performance.now();try{return oldTick.apply(this,a)}finally{t.push(performance.now()-t0);}};
   const end=()=>{stop();draw=oldDraw;tick=oldTick;obs?.disconnect();
     resolve({readyMs:renderStart,firstRAF,elapsed:+elapsed.toFixed(3),paused:battlePaused,playing,peakUnits,raf:stats(interval),tick:stats(t),draw:stats(d),presented:stats(presented),densities:[...densities],long,
        errors:(window.__arenaForgeTickErrors||0)-engineErrors,outline:AF321.partOutlineStats?.()||null,drawErrors:(window.__afDrawErrors||0)-renderErrors,
        hits:units.reduce((s,u)=>s+(u._afHits||0),0),pool:typeof afBatchBitmapPool==='undefined'?null:afBatchBitmapPool?.stats()??null});};
   const scan=ts=>{
     const dt=performance.now()-base;
     if(firstRAF===null)firstRAF=+dt.toFixed(2);
     if(renderStart===null&&window.__AFPBattleSceneFrameReady)renderStart=+dt.toFixed(2);
     if(prior!==null&&dt>1000)interval.push(ts-prior);
     prior=ts;peakUnits=Math.max(peakUnits,units.length);
     if(dt>=ms)return end();raf(scan);
   };
   base=performance.now();start(n);raf(scan);
 })};
})();
`;
new Function(probe);
(async()=>{
 const originals=files.map(f=>fs.readFileSync(f,'utf8')),sha=originals.map(v=>crypto.createHash('sha256').update(v).digest('hex'));
 const served=originals.map(s=>{assert.equal(s.split(marker).length,2);return s.replace(marker,probe+marker)});
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(served[+q.url.slice(1)]);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 try{
  const rounds=[];
  for(const [i,n,diagnostic] of [[0,24,null],[1,24,null],[1,24,null],[0,24,null]]){
   const p=await b.newPage({viewport:{width:740,height:360},deviceScaleFactor:1.5}),err=[];
   p.on('pageerror',e=>err.push(String(e)));
   await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true,sound:false,music:false}));Object.defineProperty(navigator,'hardwareConcurrency',{value:4});Object.defineProperty(navigator,'deviceMemory',{value:4});});
   await p.addInitScript(x=>{window.__qaCanvasDiag=x;},diagnostic||'');
   await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
   if(p.routeWebSocket)await p.routeWebSocket(/.*/,w=>w.close());
   const cdp=await p.context().newCDPSession(p);await cdp.send('Emulation.setCPUThrottlingRate',{rate:2});
   await p.goto('http://127.0.0.1:'+server.address().port+'/'+i,{waitUntil:'domcontentloaded',timeout:90000});
   await p.waitForFunction(()=>window.afp309BootReady&&window.afPerfRelease,null,{timeout:90000});
   const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
   const r=await p.evaluate(([n,ms])=>afPerfRelease.run(n,ms),[n,n?10500:2200]);
   assert(!err.length&&!r.errors&&!r.drawErrors&&!r.paused&&r.playing&&r.readyMs!==null&&r.raf.n>=3,JSON.stringify({err,r}));
   if(n){assert(r.peakUnits>=24&&r.hits>0,JSON.stringify(r));}
   const name=out.replace(/\.json$/,'')+'-'+rounds.length+'.jpg';await p.screenshot({path:name,type:'jpeg',quality:86});
   rounds.push({version:i,diag:diagnostic,unitsAtStart:n,under30P95:r.raf.p95>33.4,...r});fs.writeFileSync(out,JSON.stringify({sha,profile:'Cloud headless Chromium; forced low Canvas / software, synthetic 2x CPU throttle; not Android FPS',rounds},null,2));
   console.log(JSON.stringify(rounds.at(-1)));await p.close();
  }
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
