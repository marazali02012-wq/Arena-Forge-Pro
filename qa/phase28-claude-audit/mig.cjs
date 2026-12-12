'use strict';
// Migration check: progress made on an older build must survive the first boot of the new build.
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [oldF,newF,out]=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=fs.readFileSync(__dirname+'/probe.js','utf8')+fs.readFileSync(__dirname+'/ablate.js','utf8');
const serve=f=>{const s=fs.readFileSync(f,'utf8');if(s.split(marker).length!==2)throw Error('marker '+f);const body=s.replace(marker,probe+marker);const sv=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(body)});return new Promise(r=>sv.listen(0,'127.0.0.1',()=>r(sv)));};
const PICK=`(()=>{const p=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'null')||{};const o={};
for(const k of Object.keys(p).sort()){const v=p[k];o[k]=typeof v==='object'?JSON.stringify(v):v;}return o;})()`;
(async()=>{
 const b=await chromium.launch({args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 const ctx=await b.newContext({viewport:{width:740,height:360}});
 const svOld=await serve(oldF),svNew=await serve(newF);
 // Same origin is required for localStorage: serve both through one port by swapping the body.
 let cur='old';const bodies={old:fs.readFileSync(oldF,'utf8').replace(marker,probe+marker),new:fs.readFileSync(newF,'utf8').replace(marker,probe+marker)};
 const one=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(bodies[cur])});await new Promise(r=>one.listen(0,'127.0.0.1',r));
 const url='http://127.0.0.1:'+one.address().port+'/';const err={old:[],new:[]};
 try{
  const p=await ctx.newPage();p.on('pageerror',e=>err[cur].push(String(e).slice(0,300)));
  await p.addInitScript(()=>{window.__afNatural=true;localStorage.setItem('afpFtueOffV1','1');});
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto(url,{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.afStall,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  // Build real progress on the old build: matches, daily reward, chest start, trophy road settle.
  const prog=await p.evaluate(async()=>{const log=[];
   for(let i=0;i<3;i++){const r=await afStall.run(24,60000,300+i);log.push(r.summary.result);}
   try{claimDailyReward();log.push('daily')}catch(e){log.push('daily-err '+e.message)}
   try{profile.trophies=(+profile.trophies||0)+900;settleTrophyRewards();log.push('road')}catch(e){log.push('road-err '+e.message)}
   try{const r=afAwardVictoryChest();log.push(r.message);afStartChestSlot(r.index);}catch(e){log.push('chest-err '+e.message)}
   try{profile.heroLevels=profile.heroLevels||{};profile.heroLevels.archer=(+profile.heroLevels.archer||1)+2;profile.credits=(+profile.credits||0)+1234;saveProfile();}catch(e){log.push('save-err '+e.message)}
   return log;});
  await p.evaluate(()=>{try{saveProfile()}catch(_){}});await p.waitForTimeout(3000);
  const mem=await p.evaluate(()=>{const o={};for(const k of Object.keys(profile).sort()){const v=profile[k];o[k]=typeof v==='object'?JSON.stringify(v):v;}return o;});
  const before=await p.evaluate(PICK);
  const memDiff=Object.keys(mem).filter(k=>mem[k]!==before[k]).map(k=>[k,String(mem[k]).slice(0,120),String(before[k]).slice(0,120)]);const storeOld=await p.evaluate(()=>Object.keys(localStorage).length);
  cur='new';await p.reload({waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady,null,{timeout:120000});await p.waitForTimeout(4000);
  const after=await p.evaluate(PICK);const storeNew=await p.evaluate(()=>Object.keys(localStorage).length);
  const lost=[],changed=[],added=[];
  for(const k of Object.keys(before)){if(!(k in after))lost.push(k);else if(before[k]!==after[k])changed.push([k,String(before[k]).slice(0,160),String(after[k]).slice(0,160)]);}
  for(const k of Object.keys(after))if(!(k in before))added.push(k);
  const r={memDiff,prog,storeOld,storeNew,lost,changed,added,err};fs.writeFileSync(out,JSON.stringify({r,before,after},null,1));console.log(JSON.stringify(r,null,1));
 }finally{await b.close();one.close();svOld.close();svNew.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
