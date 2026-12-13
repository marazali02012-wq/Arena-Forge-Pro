'use strict';
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,vw='800']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
(async()=>{let s=fs.readFileSync(file,'utf8').replace(marker,fs.readFileSync(__dirname+'/footlab.js','utf8')+marker);const a=' window.AFNewMinions = Object.freeze({has, draw,';if(s.split(a).length===2)s=s.replace(a,' window.__afnQA={geometry,get,ready,manifest,motion};'+a);
 const b2='   const afFLx =';if(s.split(b2).length===2)s=s.replace(b2,'   st.qaS=state;st.qaF=frame;\n'+b2);
 s=s.replace('const software=/swiftshader|','const software=/__qa_never__|');
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(s);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 try{const p=await b.newPage({viewport:{width:+vw,height:360}}),errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,200)));
  await p.addInitScript((PASSIVE)=>{localStorage.setItem('afpFtueOffV1','1');for(const n of ['04','05','06','07','08','09','11','12','13','14','15'])window['__A'+n+'Audit']=new WeakMap();window.__passiveB=!!PASSIVE;},!!process.env.PASSIVE);await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.footDeath,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.click();await btn.waitFor({state:'hidden'});
  const types=process.env.TYPES?process.env.TYPES.split(','):await p.evaluate(()=>window.AF59Roster.ids());const res=[];
  for(const t of types){await p.evaluate(t=>{try{AFNewMinions.preload(t,true)}catch(_){}},t);await p.waitForTimeout(250);const r=await p.evaluate(t=>footDeath(t),t);res.push(r);console.log(JSON.stringify(r));}
  fs.writeFileSync(out,JSON.stringify({errs,res},null,1));
 }finally{await b.close();server.close();}})().catch(e=>{console.error(e);process.exitCode=1});
