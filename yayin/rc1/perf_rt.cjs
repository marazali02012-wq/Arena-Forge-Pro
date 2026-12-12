'use strict';
// RC1 real-time crowded-battle performance: the game's own requestAnimationFrame loop (no manual stepping),
// 36-unit crowd from all 59 playable types kept alive with reinforcements, headless Chromium software Canvas.
// Reports FPS, frame-interval percentiles, tick/draw CPU time, JS heap and renderer RSS. Not an Android FPS measurement.
// usage: node yayin/rc1/perf_rt.cjs HTML OUT.json SECONDS [WIDTH] [MENU_WAIT_SECONDS]
const fs = require('fs'), { createServer } = require('http'), { chromium } = require('playwright'), { execSync } = require('child_process');
const [file, out, secs = '30', width = '740', menuWait = '8'] = process.argv.slice(2);
const marker = '})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe = `
window.__rt=(()=>{const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 return {run:(sec,types)=>new Promise(resolve=>{
  let x=11;Math.random=()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296};
  window.__AF321_FORCE_2D=true;window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
  try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}
  stop();units=[];af323Shots=[];af323Resolved=[];try{af285ResetBattleEffects()}catch(_){}
  let uid=7000,i2=0;const mk=(i,team,lane,xx)=>{const type=types[(i*7+(team==='enemy'?3:0))%types.length],s=heroStats(type),dir=team==='ally'?1:-1;
   const u={uid:uid++,team,lane,x:xx,hp:s.hp*6,maxHp:s.hp*6,atk:s.atk,power:s.power,speed:dir*s.speed,mass:s.mass,cd:.3+(i%4)*.07,attackPeriod:s.period,phase:i*.11,heroType:type,level:s.level,isRoster:true,isHero:false,facingDir:dir,dots:{}};
   units.push(u);try{af264Start(u)}catch(_){};return u};
  for(let i=0;i<36;i++){const team=i%2?'enemy':'ally',lane=Math.floor(i/2)%3,depth=Math.floor(i/6);mk(i,team,lane,team==='ally'?.18+depth*.03:.82-depth*.03);i2=i+1;}
  const tickT=[],drawT=[],intervals=[],heap=[];const oT=tick,oD=draw;let spawnClock=0,lastTs=null,frames=0;
  const FL=window.__rtFlush&&typeof ctx!=='undefined'&&ctx&&ctx.getImageData?ctx:null,flushT=[];
  // RT_BREAK: round-robin cost breakdown; frame i stubs out config i%K, then forces the canvas flush so raster cost is inside the measurement.
  const XB={'x:noShadow':()=>{const o=AF321.skin2D;AF321.skin2D=function(c,K,M,V,a,f,ol,...r){return o.call(this,c,K,M,V,a,f,null,...r)};return()=>{AF321.skin2D=o}},
   'x:noVibrance':()=>{const o=window.__AFP_TROPHY_ARENA_VIBRANCE;window.__AFP_TROPHY_ARENA_VIBRANCE=false;return()=>{window.__AFP_TROPHY_ARENA_VIBRANCE=o}},
   'x:noShadowNoVibrance':()=>{const a=XB['x:noShadow'](),b=XB['x:noVibrance']();return()=>{a();b()}}};
  const BR=(window.__rtBreak||[]).map(n=>{if(n==='base')return{n,on:()=>{},off:()=>{}};if(XB[n]){let u=null;return{n,ok:true,on:()=>{u=XB[n]()},off:()=>{if(u)u();u=null}}}const parts=n.split('+');const ss=parts.map(m=>{let o;try{o=eval('typeof '+m.split('.')[0]+"!=='undefined'?"+m+':undefined')}catch(e){return null}if(typeof o!=='function')return null;const st=f=>{eval(m+'=f')};return{o,st}}).filter(Boolean);
    return{n,ok:ss.length===parts.length,on:()=>ss.forEach(x=>x.st(function(){return true})),off:()=>ss.forEach(x=>x.st(x.o))}}),brT={};let brI=0;
  draw=function(...a){let cfg=null;if(BR.length){cfg=BR[brI++%BR.length];cfg.on()}const t0=performance.now();try{return oD.apply(this,a)}finally{const t1=performance.now();if(cfg)cfg.off();drawT.push(t1-t0);if(FL||cfg){(FL||ctx).getImageData(0,0,1,1);const t2=performance.now();flushT.push(t2-t1);if(cfg)(brT[cfg.n]=brT[cfg.n]||[]).push([t1-t0,t2-t1])}}};
  tick=function(ts){const t0=performance.now();try{return oT.apply(this,arguments)}finally{tickT.push(performance.now()-t0);
    if(playing&&elapsed-spawnClock>1.6&&units.filter(u=>u.hp>0).length<42){spawnClock=elapsed;for(let k=0;k<2;k++){const team=k?'enemy':'ally';mk(i2++,team,i2%3,team==='ally'?.12:.88);}}
    for(let i=0;i<3;i++){enemyHP[i]=Math.max(enemyHP[i],30000);allyTowerHP[i]=Math.max(allyTowerHP[i],30000)}try{allySharedHP=39819;enemySharedHP=39819}catch(_){}}};
  const t0=performance.now();const errs0=(window.__arenaForgeTickErrors||0)+(window.__afDrawErrors||0);
  const watch=ts=>{if(lastTs!==null)intervals.push(ts-lastTs);lastTs=ts;frames++;if(frames%60===0&&performance.memory)heap.push(performance.memory.usedJSHeapSize);
    if(performance.now()-t0<sec*1000&&playing)requestAnimationFrame(watch);else finish();};
  last=performance.now();lastPresentedFrame=last;af316Raf=requestAnimationFrame(tick);requestAnimationFrame(watch);
  function finish(){stop();tick=oT;draw=oD;const dur=(performance.now()-t0)/1000;
   const st=a=>{const v=a.slice().sort((p,q)=>p-q),at=p=>+(v[Math.min(v.length-1,Math.floor(v.length*p))]||0).toFixed(2);return{n:v.length,p50:at(.5),p95:at(.95),p99:at(.99),max:at(1)}};
   resolve({duration:+dur.toFixed(2),frames,fps:+(frames/dur).toFixed(2),renderedFps:+(drawT.length/dur).toFixed(2),drawOver33:drawT.filter(v=>v>33.4).length,drawOver16:drawT.filter(v=>v>16.7).length,frameCost:st(tickT.filter(v=>v>0.05)),interval:st(intervals),over33:intervals.filter(v=>v>33.4).length,over50:intervals.filter(v=>v>50).length,
     tick:st(tickT),draw:st(drawT),flush:FL?st(flushT):null,breakdown:BR.length?Object.fromEntries(BR.map(c=>{const L=brT[c.n]||[];const tot=st(L.map(v=>v[0]+v[1]));return[c.n,{ok:c.ok,n:L.length,drawP50:st(L.map(v=>v[0])).p50,flushP50:st(L.map(v=>v[1])).p50,totalP50:tot.p50,totalP95:tot.p95,totalMean:L.length?+(L.reduce((q,v)=>q+v[0]+v[1],0)/L.length).toFixed(2):0}]})):null,drawPlusFlush:FL?st(drawT.map((v,i)=>v+(flushT[i]||0))):null,heapMB:{start:heap.length?+(heap[0]/1048576).toFixed(1):null,end:heap.length?+(heap.at(-1)/1048576).toFixed(1):null,max:heap.length?+(Math.max(...heap)/1048576).toFixed(1):null},
     units:units.filter(u=>u.hp>0).length,errors:(window.__arenaForgeTickErrors||0)+(window.__afDrawErrors||0)-errs0,elapsed:+elapsed.toFixed(1),
     cells:window.__afP1Cell&&window.__afP1Cell.stats?window.__afP1Cell.stats():null,skin:{vibrance:window.__AFP_TROPHY_ARENA_VIBRANCE,draws:AF321.diag&&AF321.diag.cpuSkinDraws,bakes:AF321.diag&&AF321.diag.cpuSkinBakes,mode:typeof af321Mode!=='undefined'?af321Mode:null},diag:{low:typeof LOW_POWER_DEVICE!=='undefined'?LOW_POWER_DEVICE:null,cores:navigator.hardwareConcurrency,mem:navigator.deviceMemory,cap:typeof af222W!=='undefined'?{...af222W}:null,renderMs:typeof RENDER_FRAME_MS!=='undefined'?RENDER_FRAME_MS:null}})}
 })};})();`;
function rendererRssMB() {
  try {
    const rows = execSync("ps -eo rss,args | grep -- '--type=renderer' | grep -v grep", { encoding: 'utf8' }).trim().split('\n');
    return rows.reduce((s, r) => s + (+r.trim().split(/\s+/)[0] || 0), 0) / 1024;
  } catch (_) { return null; }
}
(async () => {
  const src = fs.readFileSync(file, 'utf8'); if (src.split(marker).length !== 2) throw Error('marker');
  const page = src.replace(marker, probe + marker);
  const types = JSON.parse(process.env.RT_TYPES || '[]');
  const s = createServer((q, r) => { r.setHeader('Content-Type', 'text/html; charset=utf-8'); r.end(page); }); await new Promise(r => s.listen(0, '127.0.0.1', r));
  const b = await chromium.launch({ args: process.env.RT_GL ? ['--no-sandbox', '--disable-dev-shm-usage', '--enable-precise-memory-info', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] : ['--no-sandbox', '--disable-dev-shm-usage', '--disable-gpu', '--enable-precise-memory-info'].concat(process.env.RT_UNCAP ? ['--disable-frame-rate-limit', '--disable-gpu-vsync'] : []) });
  try {
    const p = await b.newPage({ viewport: { width: +width, height: 360 }, deviceScaleFactor: 1 }); const pe = [];
    p.on('pageerror', e => pe.push(String(e).slice(0, 200)));
    if (process.env.RT_FLUSH) await p.addInitScript(() => { window.__rtFlush = true; });
    if (process.env.RT_BREAK) await p.addInitScript(l => { window.__rtBreak = l.split(','); }, process.env.RT_BREAK);
    await p.addInitScript(() => { localStorage.setItem('afpFtueOffV1', '1'); localStorage.setItem('arenaForgeProSettingsV274', JSON.stringify({ lowGraphics: false, sound: false, music: false })); });
    await p.route(/https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); if (p.routeWebSocket) await p.routeWebSocket(/.*/, w => w.close());
    await p.goto('http://127.0.0.1:' + s.address().port, { waitUntil: 'domcontentloaded', timeout: 120000 });
    await p.waitForFunction(() => window.afp309BootReady && window.__rt, null, { timeout: 120000 });
    const btn = p.locator('button[data-act="guest"]').first(); await btn.waitFor({ state: 'visible' }); await btn.click(); await btn.waitFor({ state: 'hidden' });
    await p.waitForTimeout(+menuWait * 1000);
    const rss = []; const iv = setInterval(() => { const v = rendererRssMB(); if (v) rss.push(v); }, 2000);
    const r = await p.evaluate(([sec, t]) => __rt.run(sec, t), [+secs, types]);
    clearInterval(iv); r.rssMB = { start: rss.length ? +rss[0].toFixed(0) : null, end: rss.length ? +rss.at(-1).toFixed(0) : null, max: rss.length ? +Math.max(...rss).toFixed(0) : null };
    r.pageErrors = pe; fs.writeFileSync(out, JSON.stringify(r, null, 1)); console.log(JSON.stringify(r));
  } finally { await b.close(); s.close(); }
})().catch(e => { console.error(e); process.exit(1); });
