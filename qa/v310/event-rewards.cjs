'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [src='pass-road-candidate.html',out='event-baseline',width='800',expect='bug']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const s=fs.readFileSync(src,'utf8'),mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';a.equal(s.split(mark).length,2);
const qa=`
window.EventV310QA={
 room:()=>AF324.go('event'),
 fixture:()=>{const e=ensureLiveEvent();e.progress={battles:1,wins:3,deployed:0};return saveProfile();},
 claim:eventClaimAction,buy:eventBuyAction,
 seasonal(){
   const api=window.AFPSeasonEvents,o=afpSeNormalize();const initial=api.state();
   const early=api.claim('w1x'),future=api.claim('w2a'),rank=api.claimRank('r5');
   const w=o.weeks[1];Object.assign(w,{battles:5,wins:3,deployed:25});
   const xpBefore=profile.credits,pieces=profile.shards.af37_kilicli_asker||0,stamps=ensureLiveEvent().tokens;
   af3259ProfileWriteLocked=true;let failed;
   try{failed=api.claim('w1a');}finally{af3259ProfileWriteLocked=false;}
   const rolled=profile.credits,res=['w1a','w1b','w1c','w1x'].map(k=>api.claim(k)),dup=api.claim('w1x');
   return {initial,early,future,rank,failed,rolled,res,dup,credits:profile.credits-xpBefore,before:xpBefore,shards:(profile.shards.af37_kilicli_asker||0)-pieces,seals:ensureLiveEvent().tokens-stamps,passChests:AFPSupplyQueueSafe()};
   function AFPSupplyQueueSafe(){return (profile.battleChests||[]).filter(Boolean).length;}
 },
 block:v=>{af3259ProfileWriteLocked=v;},
 snap:()=>{const e=ensureLiveEvent();return {tokens:e.tokens,claims:[...e.claimed],credits:profile.credits,shards:{...profile.shards},target:eventShopShardTarget(),toast:document.getElementById('hubToast')?.textContent||''};}
};
`;
(async()=>{
 const server=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(s.replace(mark,qa+mark));});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
 try{
  browser=await chromium.launch({executablePath:'/tmp/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});const page=await browser.newPage({viewport:{width:Number(width),height:360},locale:'tr-TR'}),errs=[];
  const snap=()=>page.evaluate(()=>EventV310QA.snap());
  page.on('pageerror',e=>errs.push(String(e)));await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{timeout:100000});
  const boot=()=>page.waitForFunction(()=>window.afp309BootReady&&window.EventV310QA,{},{timeout:90000});
  await boot();const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  a.ok(await page.evaluate(()=>EventV310QA.fixture()));
  const start=await snap();a.equal(start.tokens,0);a.deepEqual(start.claims,[]);
  await page.evaluate(()=>{EventV310QA.claim('win5');EventV310QA.buy('credits');});const rejected=await snap();a.equal(rejected.tokens,0);a.equal(rejected.credits,start.credits);a.deepEqual(rejected.claims,[]);
  await page.evaluate(()=>EventV310QA.room());
  const free=page.locator('#af4Screen button[data-act="eventClaim:battle1"]').filter({visible:true}).first();
  await free.waitFor({state:'visible',timeout:15000});
  await page.evaluate(()=>EventV310QA.block(true));
  await free.click();const fault=await snap();await page.screenshot({path:out+'/fault.png'});
  if(expect==='bug'){a.equal(fault.tokens,5);a.deepEqual(fault.claims,['battle1']);a.match(fault.toast,/Etkinlik ödülü alındı/i);}
  else{a.equal(fault.tokens,0);a.deepEqual(fault.claims,[]);a.match(fault.toast,/kaydedilemedi/i);}
  await page.evaluate(()=>EventV310QA.block(false));
  await page.reload({timeout:90000});await boot();const afterReload=await snap();a.equal(afterReload.tokens,0);a.deepEqual(afterReload.claims,[]);
  const end=await page.evaluate(()=>{const q=EventV310QA;q.claim('battle1');q.claim('battle1');q.claim('win3');const claims=q.snap();q.block(true);q.buy('credits');const badBuy=q.snap();q.block(false);q.buy('credits');const purchase=q.snap();q.buy('credits');return {claims,badBuy,purchase,repeat:q.snap()};});
  a.equal(end.claims.tokens,15);a.deepEqual(end.claims.claims,['battle1','win3']);a.equal(end.badBuy.tokens,15);a.equal(end.badBuy.credits,start.credits);
  a.equal(end.purchase.tokens,5);a.equal(end.purchase.credits-start.credits,150);a.equal(end.repeat.tokens,5);a.equal(end.repeat.credits,end.purchase.credits);a.deepEqual(errs,[]);
  await page.reload({timeout:90000});await boot();const persisted=await snap();a.equal(persisted.tokens,5);a.equal(persisted.credits,end.purchase.credits);a.deepEqual(persisted.claims,end.claims.claims);
  const season=await page.evaluate(()=>EventV310QA.seasonal());
  a.equal(season.early.ok,false);a.equal(season.future.ok,false);a.equal(season.rank.ok,false);
  a.equal(season.failed.ok,false);a.equal(season.rolled,season.before);a.ok(season.res.every(x=>x.ok));a.equal(season.dup.ok,false);
  a.equal(season.credits,150);a.equal(season.shards,3);a.equal(season.seals,20);a.equal(season.passChests,1);
  a.deepEqual(errs,[]);fs.writeFileSync(out+'/trace.json',JSON.stringify({start,rejected,fault,afterReload,end,persisted,season,errs}));
  console.log('EVENT TEST',JSON.stringify({expect,width,fault:fault.tokens,claimedOnFault:fault.claims,toast:fault.toast,settled:persisted.tokens,credits:persisted.credits}));
 }finally{await browser?.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
