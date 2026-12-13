'use strict';
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,types]=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
(async()=>{let s=fs.readFileSync(file,'utf8').replace(marker,fs.readFileSync(__dirname+'/footlab.js','utf8')+marker);
 s=s.replace('const software=/swiftshader|','const software=/__qa_never__|');
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(s);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 try{const p=await b.newPage({viewport:{width:800,height:360}});await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');window.__dmgTrace=true;});await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.footDuel,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.click();await btn.waitFor({state:'hidden'});
  for(const t of types.split(',')){await p.evaluate(t=>{try{AFNewMinions.preload(t,true)}catch(_){}},t);await p.waitForTimeout(300);
   const r=await p.evaluate(t=>{window.__dmgLog=[];footDuel(t,360);const L=window.__dmgLog;const by={};for(const e of L){const k=e.src.split('>').filter(x=>x!=='af327DealDamage'&&x!=='http').slice(0,4).join('>');by[k]=(by[k]||0)+1;}return {n:L.length,by,sample:L.slice(0,40).map(e=>[e.t,e.d,e.src.split('>').slice(0,2).join('>')])};},t);
   console.log(t,JSON.stringify(r.by));console.log('  ',JSON.stringify(r.sample).slice(0,700));}
 }finally{await b.close();server.close();}})().catch(e=>{console.error(e);process.exitCode=1});
