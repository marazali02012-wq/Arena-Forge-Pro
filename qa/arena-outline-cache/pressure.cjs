'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2);
const signature='partOutlineStats:()=>({bytes:afPartOutlineBytes';
const inject=`qaOutlineStress:()=>{
 const colors=['rgba(64,161,255,0.28)','rgba(255,64,61,0.28)'],sources=[];
 for(let i=0;i<59;i++){
   const a=document.createElement('canvas');a.width=256;a.height=256;
   const c=a.getContext('2d');c.fillStyle=i%2?'white':'#e0bf6e';c.fillRect(48+i%11,30,150,170);sources.push(a);
 }
 let made=0,verified=0;
 const s=document.createElement('canvas');s.width=210;s.height=210;const c=s.getContext('2d');
 for(const scale of [.22,.32,.51,.81])for(const color of colors)for(const a of sources){
   const tile=afPartOutlineTile(a,0,0,256,256,scale,color);if(!tile)throw Error('cache unexpectedly refused valid tile');
   c.clearRect(0,0,210,210);c.drawImage(tile.sheet,0,0);
   if(c.getImageData(Math.floor(tile.sheet.width/2),Math.floor(tile.sheet.height/2),1,1).data[3]>0)verified++;
   made++;if(afPartOutlineBytes>afPartOutlineLimit)throw Error('overflow');
 }
 const a=sources.at(-1),prior=afPartOutlineHits;
 const warm=afPartOutlineTile(a,0,0,256,256,.81,colors[1]);
 const hit=afPartOutlineHits>prior;
 const rejected=[.02,5,NaN].every(x=>afPartOutlineTile(a,0,0,256,256,x,colors[0])===null);
 return {made,verified,hit,rejected,peak:afPartOutlinePeak,limit:afPartOutlineLimit,bytes:afPartOutlineBytes,evictions:afPartOutlineEvictions,warm:!!warm};},`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');assert.equal(src.split(signature).length,2);
 const html=src.replace(signature,inject+signature);
 const server=createServer((_,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(html)});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 try{const p=await b.newPage(),errors=[];p.on('pageerror',e=>errors.push(String(e)));await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:90000});
 const r=await p.evaluate(()=>AF321.qaOutlineStress());
 assert(!errors.length&&r.made===472&&r.verified===472&&r.hit&&r.warm&&r.rejected&&r.evictions>0&&r.bytes<=r.limit&&r.peak<=r.limit,JSON.stringify({r,errors}));
 fs.writeFileSync(out,JSON.stringify({...r,errors},null,2));console.log(r);
 }finally{await b.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1;});
