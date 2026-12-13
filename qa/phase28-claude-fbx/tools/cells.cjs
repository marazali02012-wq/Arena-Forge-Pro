'use strict';
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,outPng,typesArg,state='walk']=process.argv.slice(2);
(async()=>{
 let src=fs.readFileSync(file,'utf8');const a=' window.AFNewMinions = Object.freeze({has, draw,';src=src.replace(a,' window.__afnQA={geometry,get,ready,manifest};'+a);
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(src);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--disable-webgl','--disable-gpu']});
 try{const p=await b.newPage({viewport:{width:800,height:360}});await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');});await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.__afnQA,null,{timeout:120000});
  const types=typesArg.split(',');await p.evaluate(ts=>ts.forEach(t=>{try{AFNewMinions.preload(t,true)}catch(_){}}),types);await p.waitForTimeout(3000);
  const urls=await p.evaluate(([types,state])=>types.map(t=>{const Q=__afnQA,m=Q.geometry[t],img=Q.get(t,state);const cols=m.cols,cp=img.naturalWidth/cols;const c=document.createElement('canvas');c.width=cp*8;c.height=cp;const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);
   for(let f=0;f<8;f++){g.drawImage(img,(f%cols)*cp,Math.floor(f/cols)*cp,cp,cp,f*cp,0,cp,cp);g.strokeStyle='#f00';g.beginPath();const fy=m[state][f][1]*cp/m.cell;g.moveTo(f*cp,fy);g.lineTo(f*cp+cp,fy);g.stroke();g.strokeStyle='#0a0';g.beginPath();g.moveTo(f*cp+cp/2,0);g.lineTo(f*cp+cp/2,cp);g.stroke();}
   return c.toDataURL();}),[types,state]);
  const q=await b.newPage({viewport:{width:1600,height:200*types.length}});await q.setContent('<body style="margin:0">'+urls.map(u=>'<img src="'+u+'" style="width:1600px;display:block">').join('')+'</body>');await q.waitForTimeout(300);await q.screenshot({path:outPng,fullPage:true});
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
