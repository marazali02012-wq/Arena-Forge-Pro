'use strict';
// Diagnostic: heap/DOM/canvas growth over consecutive natural arena matches (GC forced between matches).
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,matches='6',ms='25000',vw='740']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=fs.readFileSync(__dirname+'/probe.js','utf8')+fs.readFileSync(__dirname+'/ablate.js','utf8');
(async()=>{
 const src=fs.readFileSync(file,'utf8');if(src.split(marker).length!==2)throw Error('marker');
 const served=src.replace(marker,probe+marker);
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(served);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--js-flags=--expose-gc','--enable-precise-memory-info','--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 try{
  const p=await b.newPage({viewport:{width:+vw,height:360}}),err=[];
  p.on('pageerror',e=>err.push(String(e)));
  await p.addInitScript(()=>{window.__afNatural=true;localStorage.setItem('afpFtueOffV1','1');localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:false,sound:false,music:false}));});
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.afStall,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  const cdp=await p.context().newCDPSession(p);await cdp.send('Performance.enable');
  const meas=async tag=>{await p.evaluate(()=>{gc();gc();});await p.waitForTimeout(500);await p.evaluate(()=>gc());
   const m=await cdp.send('Performance.getMetrics');const g=k=>(m.metrics.find(x=>x.name===k)||{}).value;
   const extra=await p.evaluate(()=>({canv:document.querySelectorAll('canvas').length,imgs:document.images.length,nodes:document.getElementsByTagName('*').length,units:typeof units!=='undefined'?units.length:-1,listeners:0}));
   return {tag,heapMB:+(g('JSHeapUsedSize')/1048576).toFixed(1),nodes:g('Nodes'),docs:g('Documents'),jsListeners:g('JSEventListeners'),...extra};};
  const rows=[await meas('boot')];
  for(let i=0;i<+matches;i++){
   const r=await p.evaluate(([ms,seed])=>afStall.run(24,ms,seed),[+ms,100+i]);
   await p.evaluate(()=>{try{if(typeof playing!=='undefined'&&playing)endGame(false,'leak-probe')}catch(_){}try{if(typeof af316Raf!=='undefined'&&af316Raf)cancelAnimationFrame(af316Raf)}catch(_){}try{AF324&&AF324.go&&AF324.go('home')}catch(_){}});
   rows.push({...(await meas('after'+(i+1))),played:r.summary.elapsed,errors:r.summary.errors});
   console.log(JSON.stringify(rows[rows.length-1]));
  }
  fs.writeFileSync(out,JSON.stringify({err:err.slice(0,10),rows},null,1));
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
