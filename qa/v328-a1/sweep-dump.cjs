// Ajan 1 tanı kopyası: sweep.cjs + window.__dump çıktısı (yalnız tanı; kabul kanıtı değil).
// 59 minyon toplu görsel tarama. Yalnız yerel HTTP yanıtına test kodu eklenir; kaynak dosya değişmez.
// Kullanım: node sweep.cjs HTML OUT_DIR [ids,virgüllü] [width]
// Gerçek tick(ts) döngüsü sabit 1/30 sn adımla sürülür. Her adımda sahne karesi ve birimin
// tek başına (şeffaf tuvalde drawHero) çizimi alınır; ölçümler bu izole çizimden yapılır.
'use strict';
const fs=require('fs'),http=require('http'),path=require('path'),{chromium}=require('playwright');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const raw=fs.readFileSync(process.argv[2],'utf8');
if(raw.split(marker).length!==2)throw Error('anchor');
const probe=fs.readFileSync(path.join(__dirname,'../m59-sweep/probe.js'),'utf8');
const bake='function af318SkinBake(K,M,V,cl,old){';
if(raw.split(bake).length!==2)throw Error('bake anchor');
const src=Buffer.from(raw.replace(bake,bake+'window.__skinProbe&&window.__skinProbe(K,M,cl);').replace(marker,probe+marker));
const out=process.argv[3];fs.mkdirSync(out,{recursive:true});
const only=process.argv[4]&&process.argv[4]!=='all'?process.argv[4].split(','):null;
const width=+(process.argv[5]||800);
const server=http.createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(src)});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--disable-gpu','--proxy-server=127.0.0.1:9']});
 try{
  const p=await b.newPage({viewport:{width,height:360},deviceScaleFactor:2});
  const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.addInitScript(z=>{localStorage.setItem('afpFtueOffV1','1');window.__zoom=z;let s=326;Math.random=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};},!!process.env.ZOOM);
  await p.goto('http://127.0.0.1:'+server.address().port,{timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady,null,{timeout:120000});
  await p.locator('button[data-act=guest]').first().click({timeout:8000});
  await p.waitForTimeout(900);
  const ids=await p.evaluate(()=>sweepInit());
  const order=fs.readFileSync(path.join(__dirname,'../m59-sweep/order.txt'),'utf8').trim().split('\n').map(l=>l.split(' '));
  const M=new Map(order.map(([m,i])=>[i,m]));
  if(ids.length!==59||ids.some(i=>!M.has(i)))throw Error('roster mismatch');
  const list=order.filter(([m,i])=>!only||only.includes(m)||only.includes(i)).map(x=>x[1]);
  fs.writeFileSync(out+'/roster.json',JSON.stringify(ids));
  for(const id of list){
   const n=M.get(id);
   await p.evaluate(id=>window.AFNewMinions?.has(id)&&window.AFNewMinions.preload(id,true),id);
   await p.evaluate(id=>{let s=326;Math.random=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};sweepWarm(id);},id);
   await p.waitForTimeout(700);
   const r=await p.evaluate(id=>{let s=327;Math.random=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};return sweepRun(id);},id);
   if(!r||!r.pics){console.log("BAD",JSON.stringify(r).slice(0,500));continue;}
   for(const [k,v] of Object.entries(r.pics))fs.writeFileSync(`${out}/${n}-${k}.png`,Buffer.from(v.split(',')[1],'base64'));
   delete r.pics;r.n=n;r.errors=errs.splice(0);
   fs.writeFileSync(`${out}/${n}.json`,JSON.stringify(r));
   console.log(n,id,JSON.stringify(r.flags).slice(0,300));
   const dump=await p.evaluate(()=>window.__dump||null);if(dump)fs.writeFileSync(`${out}/${n}-dump.json`,JSON.stringify(dump));
  }
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;server.close();});
