'use strict';
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,spec]=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
(async()=>{let s=fs.readFileSync(file,'utf8').replace(marker,fs.readFileSync(__dirname+'/footlab.js','utf8')+marker);const a=' window.AFNewMinions = Object.freeze({has, draw,';if(s.split(a).length===2)s=s.replace(a,' window.__afnQA={geometry,get,ready,manifest,motion};'+a);
 if(s.split('const software=/swiftshader|').length===2)s=s.replace('const software=/swiftshader|','const software=/__qa_never__|');
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(s);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 try{const p=await b.newPage({viewport:{width:800,height:360}});await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');});await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.footTab,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.click();await btn.waitFor({state:'hidden'});
  const res=[];
  for(const it of spec.split(',')){const [t,n]=it.split(':');await p.evaluate(t=>{try{AFNewMinions.preload(t,true)}catch(_){}},t);await p.waitForTimeout(700);await p.evaluate(t=>footLab.run(t,'ally',30,1,true),t);await p.waitForTimeout(300);
   const r=await p.evaluate(([t,n])=>{const x=footTab.run(t,+n);return x;},[t,n]);res.push(r);console.log(JSON.stringify({t:r.type,counts:r.counts,rep:r.rep,D:r.D,E:r.E,win:r.metric.winLock,med:r.metric.ratioMed,lock:r.metric.lockFrac,px:r.metric.px}));}
  fs.writeFileSync(out,JSON.stringify(res,null,1));
 }finally{await b.close();server.close();}})().catch(e=>{console.error(e);process.exitCode=1});
