'use strict';
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,vw='800',typesArg='']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const lab=fs.readFileSync(__dirname+'/footlab.js','utf8');
(async()=>{
 const src=fs.readFileSync(file,'utf8');if(src.split(marker).length!==2)throw Error('marker');
 let served=src.replace(marker,lab+marker);{const a=' window.AFNewMinions = Object.freeze({has, draw,';if(served.split(a).length===2)served=served.replace(a,' window.__afnQA={geometry,get,ready,manifest,motion};'+a);}if(process.env.GL){const a='const software=/swiftshader|';if(served.split(a).length!==2)throw Error('gl anchor');served=served.replace(a,'const software=/__qa_never__|');}
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(served);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:process.env.GL?['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 try{
  const p=await b.newPage({viewport:{width:+vw,height:360}}),err=[];p.on('pageerror',e=>err.push(String(e).slice(0,200)));
  await p.addInitScript(([GLFLAG,STEPS])=>{localStorage.setItem('afpFtueOffV1','1');window.__gl=GLFLAG;window.__steps=STEPS;localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:false,sound:false,music:false}));},[!!process.env.GL,+(process.env.STEPS||300)]);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.footLab,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  const types=typesArg?typesArg.split(','):await p.evaluate(()=>window.AF59Roster.ids());
  const res=[];
  for(const t of types){
   // preload atlases then warm one run
   await p.evaluate(t=>{try{window.AFNewMinions&&AFNewMinions.preload&&AFNewMinions.preload(t,true)}catch(_){}},t);await p.waitForTimeout(600);
   await p.evaluate(t=>footLab.run(t,'ally',40,1,!!window.__gl),t);await p.waitForTimeout(400);
   const r=await p.evaluate(t=>footLab.run(t,'ally',+(window.__steps||300),1,!!window.__gl),t);res.push(r);console.log(JSON.stringify(r));
  }
  fs.writeFileSync(out,JSON.stringify({err,res},null,1));
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
