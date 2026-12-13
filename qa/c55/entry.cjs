const {chromium}=require('playwright'),fs=require('fs'),http=require('http');
const [file,out]=process.argv.slice(2);
const anchor='result=window.AFPOnlineBattleInternal.startDisguisedArena();';
const raw=fs.readFileSync(file,'utf8');
if(raw.split(anchor).length!==2)throw Error('Arena hook');
const html=Buffer.from(raw.replace(anchor,'window.markEntry();'+anchor+'window.markEnd(result);'));
const server=http.createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(html)});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--disable-gpu','--disable-dev-shm-usage','--proxy-server=127.0.0.1:9']});
 try{
 const p=await b.newPage({viewport:{width:800,height:360}});
 p.on('pageerror',e=>console.log('error',e.message.slice(0,100)));
 await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 await p.goto('http://127.0.0.1:'+server.address().port,{timeout:90000});
 await p.locator('button[data-act=guest]').first().click();
 await p.waitForTimeout(2400);
 const data=await p.evaluate(async()=>{
 let x=11;Math.random=()=>((x=Math.imul(x,1664525)+1013904223>>>0)/4294967296);
 let t=performance.now(),start,r,sync;const times=[],images=[],contexts=[],now=()=>Math.round(performance.now()-t);
 const d=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');
 Object.defineProperty(HTMLImageElement.prototype,'src',{...d,set(v){images.push([now(),v.length]);d.set.call(this,v)}});
 const get=HTMLCanvasElement.prototype.getContext;
 HTMLCanvasElement.prototype.getContext=function(k,...a){contexts.push([now(),k,this.width,this.height]);return get.call(this,k,...a)};
 const done=new Promise((resolve,reject)=>{
 window.markEntry=()=>{window.__afSeed=326;start=now();images.length=0;contexts.length=0;t=performance.now()};
 window.markEnd=result=>{sync=now();r=result;resolve()};
 setTimeout(()=>reject(Error('no entry')),24000);
 });
 AFPModeQueueV2.startModeQueue('arena','duel');
 await done;

 for(let i=0;i<12;i++)await new Promise(done=>requestAnimationFrame(()=>{times.push([now(),!!window.__AFPBattleSceneFrameReady]);done()}));
 return {start,r,sync,times,images:images.length,bytes:images.reduce((a,b)=>a+b[1],0),contexts:contexts.slice(0,12),cards:[...document.querySelectorAll('.battlePick')].map(x=>x.dataset.heroType)};
 });
 console.log(JSON.stringify(data)); await p.screenshot({path:out+'.png'});
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>server.close());
