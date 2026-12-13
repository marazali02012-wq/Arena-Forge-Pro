'use strict';
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,outPng,spec]=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
(async()=>{let s=fs.readFileSync(file,'utf8').replace(marker,fs.readFileSync(__dirname+'/footlab.js','utf8')+marker);const a=' window.AFNewMinions = Object.freeze({has, draw,';if(s.split(a).length===2)s=s.replace(a,' window.__afnQA={geometry,get,ready,manifest,motion};'+a);
 s=s.replace('const software=/swiftshader|','const software=/__qa_never__|');
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(s);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 try{const p=await b.newPage({viewport:{width:800,height:360},deviceScaleFactor:2});await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');});await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.footTab,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.click();await btn.waitFor({state:'hidden'});
  let html='<body style="margin:0;font:12px sans-serif">';
  for(const it of spec.split(',')){const [t,n]=it.split(':');await p.evaluate(t=>{try{AFNewMinions.preload(t,true)}catch(_){}},t);await p.waitForTimeout(700);await p.evaluate(t=>footLab.run(t,'ally',30,1,true),t);await p.waitForTimeout(300);
   const r=await p.evaluate(([t,n])=>footTab.run(t,+n),[t,n]);html+='<div style="display:flex;align-items:center"><div style="width:110px">'+t.replace('afn_','').replace('af37_','')+'</div>'+Array.from({length:+n},(_,i)=>r.imgs[i]?'<img src="'+r.imgs[i]+'" style="height:110px">':'<div style="width:110px">-</div>').join('')+'</div>';}
  const q=await b.newPage({viewport:{width:1000,height:400}});await q.setContent(html+'</body>');await q.waitForTimeout(400);await q.screenshot({path:outPng,fullPage:true});
 }finally{await b.close();server.close();}})().catch(e=>{console.error(e);process.exitCode=1});
