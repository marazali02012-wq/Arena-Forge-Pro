'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [src='../mod-04/flag-candidate.html',out='chest', tier='small', width='800']=process.argv.slice(2);
const fixture={small:[0,1800000,75,1],battle:[100,7200000,175,2],epic:[500,21600000,350,3]}[tier];
a.ok(fixture);const [cups,duration,reward,cardCount]=fixture;
fs.mkdirSync(out,{recursive:true});
const s=fs.readFileSync(src,'utf8'),mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';a.equal(s.split(mark).length,2);
const qa=`
window.ChestV310QA={
 room:()=>AF324.go('packs'),
 earn:()=>afAwardVictoryChest(),
 setup:()=>{profile.trophies=${cups};settleTrophyRewards();},
 snap:()=>({slots:afBattleChestSlots(),credit:profile.credits,packs:profile.packsOpened||0,shards:{...profile.shards},daily:ensureDailyMissions().progress.chests||0,reveal:document.getElementById('chestRevealBackdrop')?.innerText??'',cfg:CHEST_TYPES})
};
`;
(async()=>{
 const server=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(s.replace(mark,qa+mark));});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
 try{
 browser=await chromium.launch({executablePath:'/tmp/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});const page=await browser.newPage({viewport:{width:Number(width),height:360},locale:'tr-TR'}),errs=[];
 const state=()=>page.evaluate(()=>ChestV310QA.snap());
 const slot=i=>page.locator(`#af4Screen button[data-act="chestslot:${i}"]`).first();
 const room=async()=>{await page.evaluate(()=>ChestV310QA.room());await page.getByRole('heading',{name:'SANDIK ODASI'}).waitFor({state:'visible'});};
 const boot=async()=>{await page.waitForFunction(()=>window.afp309BootReady&&window.ChestV310QA,{},{timeout:90000});const b=page.locator('button[data-act="guest"]').first();if(await b.isVisible()){await b.click();await b.waitFor({state:'hidden'});}};
 page.on('pageerror',e=>errs.push(String(e)));await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await page.goto('http://127.0.0.1:'+server.address().port,{timeout:100000});await boot();
 await page.evaluate(()=>ChestV310QA.setup());
 await room();const empty=await state();a.equal(empty.slots.filter(Boolean).length,0);
 const earned=await page.evaluate(()=>[ChestV310QA.earn(),ChestV310QA.earn()]);a.ok(earned.every(x=>x.ok&&x.type===tier));
 await slot(0).click();const started=await state();a.equal(started.slots[0].readyAt-started.slots[0].startedAt,duration);
 await slot(1).click();await slot(0).click();const early=await state();a.equal(early.slots[1].startedAt,0);a.equal(early.packs,empty.packs);a.equal(early.credit,empty.credit);
 await page.screenshot({path:out+'/timer.png'});
 await page.reload({timeout:90000});await boot();await room();const persisted=await state();a.equal(persisted.slots[0].readyAt,started.slots[0].readyAt);
 // Advance this isolated browser's clock to simulate time elapsed while the app is closed.
 await page.clock.setFixedTime(new Date(started.slots[0].readyAt+5000));
 await page.waitForFunction(()=>document.querySelector('#af4Screen [data-chest-state="ready"]'));
 await page.screenshot({path:out+'/ready.png'});const preOpen=await state();await slot(0).click();
 const modal=page.locator('#chestRevealBackdrop .chestRevealClose');await modal.waitFor({state:'visible'});
 await page.waitForTimeout(950);
 const opened=await state();await page.screenshot({path:out+'/open.png'});fs.writeFileSync(out+'/snapshot.json',JSON.stringify({empty,earned,started,early,persisted,preOpen,opened,errs}));console.log('DELTA',JSON.stringify({tier,empty:empty.credit,early:early.credit,persisted:persisted.credit,preOpen:preOpen.credit,opened:opened.credit,reveal:opened.reveal,packs:[preOpen.packs,opened.packs],daily:[preOpen.daily,opened.daily],cfg:opened.cfg[tier]}));a.equal(opened.credit-preOpen.credit,reward);a.equal(opened.packs-empty.packs,1);a.equal(opened.daily-empty.daily,1);a.equal(opened.slots[0],null);
 a.match(opened.reveal,new RegExp(reward+'.*kredi','i'));a.equal(await page.locator('#chestRevealBackdrop .chestRevealCard').count(),cardCount);
 await page.screenshot({path:out+'/open.png'});await modal.click();await page.locator('#chestRevealBackdrop').waitFor({state:'detached'});await slot(1).click();
 const next=await state();a.ok(next.slots[1].startedAt>0);a.equal(next.packs,opened.packs);
 await page.reload({timeout:90000});await boot();await room();
 const reloaded=await state();a.equal(reloaded.credit,opened.credit);a.equal(reloaded.packs,opened.packs);a.equal(reloaded.slots[0],null);
 a.deepEqual(errs,[]);a.equal(await slot(0).count(),0);a.equal(reloaded.slots[1].startedAt,next.slots[1].startedAt);
 fs.writeFileSync(out+'/trace.json',JSON.stringify({empty,earned,started,early,persisted,preOpen,opened,reloaded,next,errs}));console.log('CHEST TEST PASS',JSON.stringify({tier,width,duration,credits:opened.credit-preOpen.credit,unlocks:opened.packs-empty.packs,daily:opened.daily-empty.daily,seen:opened.reveal}));
 }finally{await browser?.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
