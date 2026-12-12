'use strict';
// Diagnostic: detect units that have an enemy in their own attack reach but do not attack.
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,nUnits='24',ms='20000',seedArg='58582',vw='740']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=fs.readFileSync(__dirname+'/probe.js','utf8')+fs.readFileSync(__dirname+'/ablate.js','utf8');
(async()=>{
 const src=fs.readFileSync(file,'utf8');if(src.split(marker).length!==2)throw Error('marker');
 const served=src.replace(marker,probe+marker);
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(served);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:process.env.GL?['--js-flags=--expose-gc','--enable-precise-memory-info','--no-sandbox','--disable-dev-shm-usage','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']:['--js-flags=--expose-gc','--enable-precise-memory-info','--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 try{
  const p=await b.newPage({viewport:{width:+vw,height:360},deviceScaleFactor:+(process.env.DSF||1)}),err=[];
  p.on('pageerror',e=>err.push(String(e)));p.on('console',m=>{if(m.type()==='error')err.push('console:'+m.text().slice(0,300))});
  await p.addInitScript(([m,ro,nat,gl])=>{window.__afHpMul=m;window.__afNatural=nat;window.__afGL=!!gl;if(ro)window.__afRoster=ro.split(',');localStorage.setItem('afpFtueOffV1','1');localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:false,sound:false,music:false}));},[+(process.env.HPMUL||6),process.env.ROSTER||'',!!process.env.NAT,!!process.env.GL]);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  if(p.routeWebSocket)await p.routeWebSocket(/.*/,w=>w.close());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.afStall,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  let cdp=null;if(process.env.PROF){cdp=await p.context().newCDPSession(p);await cdp.send('Profiler.enable');await cdp.send('Profiler.setSamplingInterval',{interval:200});await cdp.send('Profiler.start');}
  const r=await p.evaluate(([n,ms,seed])=>afStall.run(n,ms,seed),[+nUnits,+ms,+seedArg]);
  if(cdp){const {profile}=await cdp.send('Profiler.stop');fs.writeFileSync(process.env.PROF,JSON.stringify(profile));}
  if(process.env.ABLATE){r.ablate=await p.evaluate(([l,sv])=>{if(l)window.__afAblSys=l.split(',');if(sv)window.__afAblSave=sv;return afAblate()},[process.env.ABLSYS||'',process.env.ABLSAVE||'']);for(const k of ['saveBase','saveAbl'])if(r.ablate[k]){fs.writeFileSync(out.replace(/\.json$/,'-'+k+'.png'),Buffer.from(r.ablate[k].split(',')[1],'base64'));delete r.ablate[k];}console.log(JSON.stringify(r.ablate));}
  if(out){await p.screenshot({path:out.replace(/\.json$/,'.png')});fs.writeFileSync(out,JSON.stringify({err,r},null,1));}
  console.log(JSON.stringify({err:err.slice(0,5),summary:r.summary}));
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
