'use strict';
// Diagnostic: pixel memory held by offscreen canvases and decoded images during a natural match.
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,ms='40000',vw='740']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=fs.readFileSync(__dirname+'/probe.js','utf8')+fs.readFileSync(__dirname+'/ablate.js','utf8');
(async()=>{
 const src=fs.readFileSync(file,'utf8');const served=src.replace(marker,probe+marker);
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(served);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu','--js-flags=--expose-gc']});
 try{
  const p=await b.newPage({viewport:{width:+vw,height:360}});
  await p.addInitScript(()=>{window.__afNatural=true;localStorage.setItem('afpFtueOffV1','1');
   const C=window.__cv=new Set(),I=window.__im=new Set(),stack=new Map();const ce=Document.prototype.createElement;
   Document.prototype.createElement=function(t){const e=ce.apply(this,arguments);if(String(t).toLowerCase()==='canvas'){const s=(new Error().stack||'').split('\n').slice(2,4).join('|').replace(/http:\/\/127[^:]*:/g,'');C.add(new WeakRef(e));stack.set(e,s);}return e;};
   const OI=window.Image;window.Image=function(...a){const e=new OI(...a);I.add(new WeakRef(e));return e;};window.Image.prototype=OI.prototype;
   if(window.OffscreenCanvas){const O=window.OffscreenCanvas;window.OffscreenCanvas=function(w,h){const e=new O(w,h);C.add(new WeakRef(e));stack.set(e,'offscreen');return e;};window.OffscreenCanvas.prototype=O.prototype;}
   window.__cvStack=stack;});
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.afStall,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  const meas=tag=>p.evaluate(tag=>{gc();let cn=0,cpx=0,inn=0,ipx=0;const by={};
   for(const r of window.__cv){const e=r.deref();if(!e)continue;const px=(e.width||0)*(e.height||0);if(!px)continue;cn++;cpx+=px;const k=(window.__cvStack.get(e)||'?').slice(0,160);const o=by[k]||(by[k]={n:0,mb:0});o.n++;o.mb+=px*4/1048576;}
   for(const r of window.__im){const e=r.deref();if(!e||!e.complete)continue;const px=(e.naturalWidth||0)*(e.naturalHeight||0);if(!px)continue;inn++;ipx+=px;}
   for(const e of document.images){const px=(e.naturalWidth||0)*(e.naturalHeight||0);ipx+=0;}
   const top=Object.entries(by).map(([k,v])=>[k,v.n,+v.mb.toFixed(1)]).sort((a,b)=>b[2]-a[2]).slice(0,12);
   return {tag,canvases:cn,canvasMB:+(cpx*4/1048576).toFixed(1),images:inn,imageMB:+(ipx*4/1048576).toFixed(1),domImgs:document.images.length,top};},tag);
  const rows=[await meas('home')];
  await p.evaluate(ms=>afStall.run(24,ms,9),+ms);rows.push(await meas('after-match'));
  await p.evaluate(ms=>afStall.run(24,ms,10),+ms);rows.push(await meas('after-match2'));
  fs.writeFileSync(out,JSON.stringify(rows,null,1));
  for(const r of rows)console.log(JSON.stringify({...r,top:r.top.slice(0,8)}));
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
